# Manual code review in the format of /sc:auggie-review: snapshot of tests

**Target**: snapshot, tests (commit 46dd933c7 of branch ironbelly/cleanupaudit-fable)
**Reviewer**: manual review in the format of /sc:auggie-review (depth=deep, focus=all). THE AUGGIE PASS DID NOT RUN. The command itself did not succeed: its contract is `.dev/audits/fable-auggie-review/cli/return-contract.yaml` (failed).
**Generated**: 2026-12-25 02:30 UTC
**Source PR**: none (snapshot)
**Base ↔ Head**: none (snapshot)
**Stats**: 3 reviewer chunks, 53 findings (0 dropped during grounding)

> **The auggie pass did not run.** The `auggie` program is not installed on this machine and the protocol says to
> stop without it. On the recommendation of the coordinator's decision tool this is a manual review in the command's
> format: one `auggie-reviewer` agent (model alias `fable`) per chunk wrote the findings, a second, separate agent
> re-read the real lines for every finding (confirmed, refuted or uncertain), and a script checked every quoted line
> against the cited file. A confirmed finding carries the checker's grade. An uncertain one is lowered one tier unless
> its category floor prevents that. A refuted one is dropped (see `audit.log`). Nothing was run.

---

## Summary

53 grounded findings: 0 critical, 0 high, 3 medium, 48 low, 2 nit. Recommendation by the rubric's table: **Approve with comments**. This is a whole-area snapshot, so the recommendation describes the state of the code, not a pull request.

## Findings

### 🔴 Critical (block merge)

None.

### 🟠 High (should fix before merge)

None.

### 🟡 Medium (fix if cheap, otherwise file followup)

#### M1. The end-to-end --no-mcp test always skips, and its probe looks for text the product does not contain
- **File**: `tests/cli/eval/test_no_mcp_skip.py:506`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `tests-1#3`)
- **Evidence**:
  ```python
  if not _no_mcp_runtime_wired():
  ```
- **Why this matters**: _no_mcp_runtime_wired (lines 438-461) needs the string capability_gate: in the source of eval_run; that string does not occur anywhere in src/superclaude/cli/eval/commands.py, so the test always skips. The other half of the probe (line 459, the text no_mcp:) is satisfied by the parameter annotation alone, so it proves nothing. The product builds the gate object for --no-mcp and deletes it straight away (commands.py:1854-1855), so the flag has no tested runtime effect. The skip message also cites commands.py lines 1537-1548, which no longer hold that code.
- **Recommendation**: Decide whether --no-mcp is meant to skip MCP-tagged evals at run time; if yes, wire it and let this test run by checking behaviour (patched _run_one_spec) instead of scanning source text; if no, delete the test and fix the help text.
- **Orchestrator check**: tests/cli/eval/test_no_mcp_skip.py:459-461 needs the text capability_gate: in eval_run's source; that text is nowhere in src/superclaude/cli/eval/commands.py, while no_mcp: is matched by the parameter line 1665 alone, so line 506 always skips. commands.py:1850-1855 builds the gate and deletes it, no_mcp is not used again in eval_run, and the skip message's line numbers 1537-1548 are stale (run_one is at 1899).

#### M2. Three 'differential' gate tests call the stand-in they just installed, so they check the test's own fake and not the product
- **File**: `tests/pr_submit/test_gate_helper_differentials.py:535`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `tests-2#1`)
- **Evidence**:
  ```python
  assert diagnosis_mod._stale_blockers(data, None, None, "bbb") == []
  ```
- **Why this matters**: The test replaces diagnosis._stale_blockers with the test-local _naive_stale_blockers (line 533) and then calls that same name directly, so the assertion only checks what the fake returns. The same shape is at lines 397-401 (lockgate._emission_shape_observed) and 421-426 (diagnosis._resolve_optional_path). The module docstring (lines 10-14) says a differential shows a downstream observation flip and proves the mutation is detected; here no product code runs after the swap, so this half can never fail whatever the product does, yet tests/pr_submit/conftest.py counts it as the required differential coverage for the helper.
- **Recommendation**: After installing the naive helper, call a real caller of it (the lock gate or the diagnosis entry point) and assert that caller's result flips, as the candidate.* differentials in the same file do through derive_candidate.
- **Orchestrator check**: tests/pr_submit/test_gate_helper_differentials.py:397-401, 421-426 and 533-535 each install a test-local _naive_* function (defined at lines 218, 225, 459 of the same file) with monkeypatch.setattr and then call that same module attribute directly, so the second assertion only checks the fake; the real callers (diagnosis.py:134 and :182, lockgate.py:58) are never run after the swap. The same shape also exists at lines 375-379 for lockgate._paths_resolve, so it is four tests, not three.

#### M3. Reflexion lookup tests pass a string to a function that takes a dict, so the lookup can never match
- **File**: `tests/unit/test_reflexion.py:65`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `tests-3#1`)
- **Evidence**:
  ```python
  solution = reflexion.get_solution(error_signature)
  
  # Note: Actual implementation might return None if not implemented yet
  # This test documents expected behavior
  assert solution is None or isinstance(solution, str)
  ```
- **Why this matters**: get_solution takes the error as a dict and builds its search text from the keys error_type, error_message and test_name. The test passes a plain string, so the key checks become substring checks that are false, the search text is empty and the result is always None. The assertion then accepts None, and its other half (a string) is a type the function never returns: a real hit is a dict and would fail the test. The test named test_get_solution_for_known_error therefore never looks up the error it just recorded. The same pattern repeats at lines 94-96 and 132-135.
- **Recommendation**: Pass the same kind of dict that record_error received and assert that the returned dict holds the recorded solution text.
- **Orchestrator check**: tests/unit/test_reflexion.py:64-69, 93-96 and 131-135 pass a plain string to get_solution; src/superclaude/pm_agent/reflexion.py:155-168 then does substring checks for the key names, which are false, so the search text is empty and reflexion.py:238-239 returns no match, giving None every time. A real hit is a dict (reflexion.py:210-215), which the assertion would reject, and a search of the tests folder finds no other test that calls get_solution, so the lookup has no working test.

### 🟢 Low (nice-to-have)

#### L1. Orphan-module detection test skips instead of failing when nothing is detected
- **File**: `tests/audit/test_eval_wiring_multifile.py:235`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-1#7`)
- **Evidence**:
  ```python
  pytest.skip(
  ```
- **Why this matters**: test_detects_orphan_module asserts only inside `if orphan_files:` (line 228). If analyze_orphan_modules returns no findings at all, which is exactly the regression the test is named for, the test skips. It can fail only when the analyzer finds some other orphan but not transform_step. The neighbouring test_no_orphan_modules (lines 200-203) asserts inside a loop over findings and passes trivially on an empty list too, though there an empty list is the expected result.
- **Recommendation**: Assert that a finding for transform_step exists; if the analyzer genuinely cannot see it from this scan root, mark the test xfail(strict=True) with that reason so a change in behaviour is noticed.
- **Orchestrator check**: tests/audit/test_eval_wiring_multifile.py:228-237 asserts only inside if orphan_files: and calls pytest.skip in the else branch, so an analyzer that finds no orphan at all gives a skip, not a failure. test_no_orphan_modules at lines 195-203 does loop over findings as described.

#### L2. Execution Context tests assert only on a hand-written fixture file, not on anything the product generates
- **File**: `tests/audit/test_execution_context_full.py:66`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-1#15`)
- **Evidence**:
  ```python
  block = _extract_header_range(FIXTURE.read_text(encoding="utf-8"))
  ```
- **Why this matters**: The module docstring (lines 3-6) says a fully-populated BUILD_REQUEST produces a header block with three labelled bullets, but no generator is called: every test reads the checked-in tests/audit/fixtures/execution_context/fully_populated.md and asserts on its fixed content. The tests can fail only if someone edits the fixture, so they give no evidence about the behaviour they are named for. tests/audit/test_execution_context_minimal_buildrequest.py has the same shape (lines 45-73) and imports nothing from the product.
- **Recommendation**: Generate the block with the real builder and compare it with the fixture, or rename the tests to say they pin a reference document.
- **Orchestrator check**: tests/audit/test_execution_context_full.py imports only pathlib (line 13) and every test reads the checked-in fixture (lines 41-77); no generator is called although the docstring at lines 3-6 says a BUILD_REQUEST produces the block. tests/audit/test_execution_context_minimal_buildrequest.py lines 15 and 41-87 have the same shape.

#### L3. Three halt-rule test modules test a re-implementation that lives in the tests folder, and the promised check against the skill text is missing
- **File**: `tests/audit/test_monotonicity_halt_F_5_5_5.py:50`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `tests-1#14`)
- **Evidence**:
  ```python
  from _halt_emitter import (  # noqa: E402
  ```
- **Why this matters**: tests/audit/_halt_emitter.py is a pure-Python model of a prose rule written for these tests; no product module is imported by test_monotonicity_halt_F_5_5_5.py, test_regression_halt_pass1_fail2.py or test_slow_shrink_continues.py, so they pass whatever the shipped skill says. Each module docstring lists a fifth check (lines 25-26 here) that the skill contract table still contains the exact halt string, but no test reads any skill file: the section headed Static schema / source guards (lines 82-84) is empty and REPO_ROOT (line 43) is unused. The docstring also says the halt string is 24 bytes (line 17) while the test asserts 25 (line 110).
- **Recommendation**: Add the missing check that reads the installed skill source and asserts both halt strings appear verbatim, or state plainly in the docstrings that these tests cover a reference model only.
- **Orchestrator check**: tests/audit/test_monotonicity_halt_F_5_5_5.py imports only from tests/audit/_halt_emitter.py (lines 50-54), whose own imports are dataclasses and typing; REPO_ROOT (line 43) is unused, the Static schema section (lines 81-84) is empty, docstring item 5 (lines 25-26) has no test, and line 17 says 24 bytes while line 110 asserts 25. test_regression_halt_pass1_fail2.py (item 5 at 33-35) and test_slow_shrink_continues.py (empty section at 147-149) read no skill file either. Lowered from medium: the rule is prose in a skill, off any critical path, and the fault is a missing check plus stale docstrings.

#### L4. Import-boundary test reads its source through a path relative to the current directory and skips when it is not found
- **File**: `tests/audit/test_wiring_gate.py:985`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-1#8`)
- **Evidence**:
  ```python
  wiring_gate_path = Path("src/superclaude/cli/audit/wiring_gate.py")
  ```
- **Why this matters**: The path resolves against the process working directory. Run from any directory other than the repository root (or after another test changes directory), the file is not found and the test silently skips with wiring_gate.py not found, so the import rule is not checked and nobody is told the file moved.
- **Recommendation**: Build the path from Path(__file__).resolve().parents[2] and assert the file exists instead of skipping.
- **Orchestrator check**: tests/audit/test_wiring_gate.py:985-987 builds Path("src/superclaude/cli/audit/wiring_gate.py") relative to the current directory and skips when it does not exist, so the import check is silently dropped when pytest is not started from the repository root. No conftest in tests changes the directory.

#### L5. Stale exclusion entry makes every load of the lane table emit a warning
- **File**: `tests/ci_support/lanes.yaml:14`
- **Category**: dead-code
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: medium; id `tests-3#17`)
- **Evidence**:
  ```yaml
  - path: tests/sprint/test_property_based.py
  ```
- **Why this matters**: The folder tests/sprint does not exist (the comment on line 13 says so). The loader warns for every exclusion path that is missing (tests/ci_support/lanes.py:90-94), and tests/conftest.py:21 loads the table at import, so each pytest process and each parallel worker raises the warning. The comment in tests/conftest.py:18 still explains the entry as a missing dependency, and tests/ci_support/test_lanes.py:220 pins the stale value.
- **Recommendation**: Remove the entry and update the comment and the pinning test.
- **Orchestrator check**: tests/ci_support/lanes.yaml:13-15 keeps an exclusion for tests/sprint/test_property_based.py, a folder that does not exist here; tests/ci_support/lanes.py:90-94 warns for each missing exclusion path and tests/conftest.py:21-23 loads the table at import. pyproject.toml has no warning filter, the comment at tests/conftest.py:17-18 still gives the missing-dependency reason, and tests/ci_support/test_lanes.py:220 pins the value. Whether the warning is displayed in CI output was not checked.

#### L6. A module-level pytest.skip without allow_module_level turns a missing console script into a collection error
- **File**: `tests/cli/eval/test_exit_codes.py:78`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: medium; id `tests-1#4`)
- **Evidence**:
  ```python
  pytest.skip(
  ```
- **Why this matters**: _resolve_superclaude_bin is called at import time (line 84: SUPERCLAUDE_BIN = _resolve_superclaude_bin()). pytest rejects pytest.skip raised during module import unless allow_module_level=True is passed, and reports a collection error instead of a skip. On a host where the superclaude script is not installed the whole run errors, which is the opposite of the clean skip the message promises. tests/cli/eval/test_retention_policy.py lines 75 and 81 repeat the pattern.
- **Recommendation**: Pass allow_module_level=True, or resolve the binary inside a fixture and skip from there.
- **Orchestrator check**: tests/cli/eval/test_exit_codes.py:78-84 and tests/cli/eval/test_retention_policy.py:75-81 call pytest.skip at import time without allow_module_level. The installed pytest (.venv/lib/python3.11/site-packages/_pytest/python.py:564-572) turns exactly that into a CollectError. Only reached on a host with no superclaude script; not run here.

#### L7. The process-level test for exit code 1 is skipped forever because it waits for a function that does not exist
- **File**: `tests/cli/eval/test_exit_codes.py:224`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `tests-1#1`)
- **Evidence**:
  ```python
  if not hasattr(_commands_mod, "_build_expects_from_spec"):
  ```
- **Why this matters**: The name _build_expects_from_spec appears nowhere in the repository except these two lines of this test (searched every .py file), so test_exit_code_1_failing_run always skips. The mapping from a failed eval to process exit code 1 therefore has no process-level test, while the test name suggests it is covered. If the guard were ever removed the test would also fail for a different reason: it passes tmp_path as --output-dir (line 259), which tests/cli/eval/conftest.py lines 7-12 says is outside the allowed scratch roots.
- **Recommendation**: Either build the failing run with the pieces that exist today (monkeypatched executor or a failing expect callable) or delete the test and record the gap. Use the allowlisted_output_dir fixture for the output folder.
- **Orchestrator check**: tests/cli/eval/test_exit_codes.py:224-230 skips unless commands has _build_expects_from_spec; a search of every .py file finds that name only at lines 224 and 226 of this test, and src/superclaude/cli/eval/commands.py:1478 still passes expect_callables=(), so the test always skips. The tmp_path remark also holds (line 259; commands.py:1737-1757 checks --output-dir against the base allowlist). Lowered from medium: the skip is visible with its reason and the eval command is not on a critical path.

#### L8. The exit code 3 test and the disk-budget breach test always skip because the product only ever returns the null executor
- **File**: `tests/cli/eval/test_exit_codes.py:391`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `tests-1#2`)
- **Evidence**:
  ```python
  if type(_executor_sample).__name__ == "_NullLifecycleExecutor":
  ```
- **Why this matters**: src/superclaude/cli/eval/commands.py lines 1407-1408 return _NullLifecycleExecutor unconditionally, so this condition is always true and test_exit_code_3_interrupted_run never runs its SIGINT assertion. The same guard at tests/cli/eval/test_retention_policy.py line 325 permanently skips the disk-budget breach test. Two operator-facing exit paths (interrupt, disk budget) have no end-to-end test, and the suite reports them as skips, not gaps.
- **Recommendation**: Monkeypatch _resolve_executor_factory with a slow fake executor (the product docstring at commands.py:1397-1398 says tests do this) so the signal and disk-budget paths run, or remove the two tests and track the gap in an issue.
- **Orchestrator check**: src/superclaude/cli/eval/commands.py:1407-1408 returns _NullLifecycleExecutor with no other branch, so the guards at tests/cli/eval/test_exit_codes.py:390-398 and tests/cli/eval/test_retention_policy.py:324-332 are always true and both tests always skip. Lowered from medium: the skips state their reason, and the suggested monkeypatch would not reach these tests because they start the command as a separate process.

#### L9. Hard-guard tests point the code under test at the developer's real ~/.claude folder, and the module text contradicts what the tests now assert
- **File**: `tests/cli/eval/test_hard_guard_real_home.py:272`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: medium; id `tests-1#21`)
- **Evidence**:
  ```python
  home_root=real_claude_dir,
  ```
- **Why this matters**: The tests pass Path.home()/.claude as the scratch root to HomeIsolation.setup, so a regression in the guard writes into the real folder of whoever runs the suite; the cleanup fixture (lines 224-238) removes only entries with one prefix and does not run if the process is killed. The snapshot also reads every top-level file of that folder (line 179). The module docstring (lines 60-65) and the cleanup fixture docstring (lines 209-217) say mkdtemp runs before the guard and leaks an empty folder there, while the test at lines 319-328 says the pre-check now fires before mkdtemp and nothing is created.
- **Recommendation**: Point HOME at a tmp_path copy with monkeypatch (as tests/cli/eval/test_hook_adapter.py line 207 does) so the same guard is tested without touching the real folder, and update the two stale docstrings.
- **Orchestrator check**: tests/cli/eval/test_hard_guard_real_home.py:122 and 270-279 pass the real Path.home()/.claude as home_root (no conftest overrides HOME), line 179 reads every top-level file, and the cleanup at 224-238 removes only prefixed entries. Lines 60-65 and 209-217 say mkdtemp runs before the guard while lines 319-328 say the pre-check now fires first. Using the real folder is the stated purpose of the test, so the write risk exists only if the guard regresses.

#### L10. Performance budget assertion is unreachable when the budget is exceeded
- **File**: `tests/cli/eval/test_perf_home_setup.py:257`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-1#12`)
- **Evidence**:
  ```python
  if p50 > BUDGET_SEC:
  ```
- **Why this matters**: When the median exceeds the budget the test calls pytest.xfail and stops; the assert p50 <= BUDGET_SEC at line 267 runs only when it is already true. The budget check can therefore never produce a failure on any host, fast or slow, so a real slowdown of HOME setup shows up only as an expected failure.
- **Recommendation**: Gate the xfail on a host property (as tests/cli/eval/test_suite_runtime.py lines 272-284 does with free memory) and let the budget assertion fail on qualifying hosts.
- **Orchestrator check**: tests/cli/eval/test_perf_home_setup.py:257-265 calls pytest.xfail whenever p50 > BUDGET_SEC, so the assert at 267-269 is reached only when it already holds. The comment at 254-256 shows the non-strict xfail is deliberate, but the budget can never fail a run.

#### L11. Smoke test writes a run folder under /tmp/eval-runs and never removes it, which can also break the write-leak tests of parallel workers
- **File**: `tests/cli/eval/test_single_command.py:224`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: medium; id `tests-1#6`)
- **Evidence**:
  ```python
  output_dir = Path("/tmp/eval-runs") / f"t04_11_{os.getpid()}_{id(tmp_path):x}"
  ```
- **Why this matters**: The folder is created outside tmp_path and there is no cleanup in the test; 16 leftover t04_11_* folders were present in /tmp/eval-runs on this host when checked. The shared snapshot helper in tests/cli/eval/conftest.py (lines 68-74) ignores only folders named pytest-<12 hex>, so while this test and its uv subprocess write into t04_11_*, a rejection test in another pytest-xdist worker (for example tests/cli/eval/test_schema_id_rejection.py lines 415-430) sees new entries between its two snapshots and fails. CI runs with -n auto (.github/workflows/test.yml:122). The name also uses id(tmp_path), a memory address, as its uniqueness source.
- **Recommendation**: Use the allowlisted_output_dir fixture, which mints a pytest-<hex> folder the snapshot filter skips and removes it afterwards.
- **Orchestrator check**: tests/cli/eval/test_single_command.py:224-285 creates /tmp/eval-runs/t04_11_* and never removes it; 16 such folders exist on this host. tests/cli/eval/conftest.py:72 filters only pytest-<12 hex> names, so the snapshot tests (test_schema_id_rejection.py:415-430) can see these writes under -n auto (.github/workflows/test.yml:122). Lowered from medium: the cross-worker failure needs a write to land in the few milliseconds between two snapshots and is not shown to have happened.

#### L12. Two skill-contract tests compare the working tree with HEAD, so they check nothing on a clean checkout
- **File**: `tests/cli/reflect/test_shadow_skill_contract.py:54`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-1#17`)
- **Evidence**:
  ```python
  diff = git("diff", "HEAD", "-U0", "--", SKILL_REL)
  ```
- **Why this matters**: On a clean checkout (CI, or any run after committing) the diff is an empty string, the for loop at line 81 has no hunks and no assertion runs, so test_skill_changes_are_confined_to_the_allowed_sections passes whatever the commit changed. test_no_new_src_superclaude_hit_in_the_skill_directory (lines 91-111) has the same shape: it counts hits at HEAD and in the working tree, which are equal once committed, so now <= before always holds. Both rules are enforced only between an edit and its commit.
- **Recommendation**: Compare against a fixed base (a pinned count, a pinned section digest, or the merge base with the development branch) so a committed violation fails.
- **Orchestrator check**: tests/cli/reflect/test_shadow_skill_contract.py:54 diffs the working tree against HEAD; with no uncommitted change the loop at line 81 finds no hunk and nothing is asserted. Lines 92-111 compare a count at HEAD with a count in the working tree, which are equal once committed, so now <= before always holds.

#### L13. Test named live tavily search smoke makes no call and only asserts two constants
- **File**: `tests/cli/test_install_mcp_tavily.py:372`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-1#19`)
- **Evidence**:
  ```python
  def test_live_tavily_search_smoke():
  ```
- **Why this matters**: The name and docstring promise a live presence check that confirms the pinned entry resolves, and the test is gated on TAVILY_API_KEY being set (line 371). The body only checks that a dictionary entry ends with a version string and names an environment variable; nothing is resolved or contacted and the key is never used. The gate means these two offline assertions are skipped in CI for no reason.
- **Recommendation**: Remove the skip and rename the test to say it pins the registry entry, or make it do the live check it is named for.
- **Orchestrator check**: tests/cli/test_install_mcp_tavily.py:371-376: the test is skipped without TAVILY_API_KEY, yet its body only asserts two values of install_mcp.MCP_SERVERS["tavily"]; nothing is contacted and the key is never read.

#### L14. Seven placeholder tests that always skip
- **File**: `tests/hooks/test_launch_level_observations.py:453`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-3#11`)
- **Evidence**:
  ```python
  pytest.skip(f"{item}: needs a real governed session and has not been run")
  ```
- **Why this matters**: test_pending_live_observation is parametrized over the seven names in _PENDING (line 101) and its whole body is an unconditional skip. It shows seven skipped results on every run and can never run or fail; it is a to-do list kept as tests.
- **Recommendation**: Keep the list as data (the gate test at line 128 already reads it) and drop the always-skipped test, or link each item to its issue.
- **Orchestrator check**: tests/hooks/test_launch_level_observations.py:451-453 is parametrized over the seven names of _PENDING (line 101) and its whole body is an unconditional pytest.skip. This is deliberate (the docstring at lines 122-124 says the pending items are 'skipped here'), so it is a to-do list shown as seven skips, not a defect in behaviour.

#### L15. Skip condition for finished work can silently skip 31 push-hook tests
- **File**: `tests/hooks/test_launch_level_pre_push.py:1364`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: medium; id `tests-3#12`)
- **Evidence**:
  ```python
  needs_seam = pytest.mark.skipif(
  ```
- **Why this matters**: The mark skips a test when the hook has no line starting with L2_GIT=, with the reason that the hook has none until Task 10 (version 5). The same file already vendors the version 5 hook and speaks of a version 6 edit (line 1358), so that work is done. If a later edit renames or reformats that one line, the 31 tests marked needs_seam (and the two inline copies at lines 1530 and 1802) turn into skips instead of failures.
- **Recommendation**: Replace the skip with a plain assertion that the hook has the line, so losing it fails the run.
- **Orchestrator check**: tests/hooks/test_launch_level_pre_push.py:1361-1367 skips when the hook has no line starting with L2_GIT=; 31 tests carry @needs_seam and lines 1530 and 1802 repeat the condition inline. The hook has that line now (src/superclaude/hooks/scripts/launch-level-pre-push.sh:29) and the version 5 copy is vendored (line 1359), so the 'until Task 10' reason is out of date, and the only unconditional check of the line (line 1463) sits in a helper reached from the skipped tests.

#### L16. Expected-failure test is not strict, so a fix of the known gap goes unnoticed
- **File**: `tests/hooks/test_launch_level_pre_push.py:3468`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: medium; id `tests-3#13`)
- **Evidence**:
  ```python
  @pytest.mark.xfail(
  ```
- **Why this matters**: The test documents a known gap (a marker file that exists only during one git call) and is marked as an expected failure with strict=False. If the hook starts refusing that case, the test passes quietly and the stated gap stays written down as open. Other expected failures in this suite use strict=True (tests/hooks/test_launch_level_guard.py:1850).
- **Recommendation**: Set strict=True so an unexpected pass fails the run and the note is updated.
- **Orchestrator check**: tests/hooks/test_launch_level_pre_push.py:3468-3471 marks the stated-gap test as an expected failure with strict=False, so an unexpected pass is reported quietly and does not fail the run. tests/hooks/test_launch_level_guard.py:1850-1852 uses strict=True for its expected failures.

#### L17. Plugin tests with an empty body or `assert True`
- **File**: `tests/integration/test_pytest_plugin.py:184`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-3#5`)
- **Evidence**:
  ```python
  pass
  ```
- **Why this matters**: test_pytest_markers_registered has only comments and `pass`, so the marker registration it names is not checked. test_plugin_loaded (line 194) and test_integration_marker_works (line 216) assert the constant True. All three pass whatever the plugin does.
- **Recommendation**: Assert the four marker names against request.config.getini('markers'), and delete the two constant tests (the provenance class above them already proves the plugin is loaded).
- **Orchestrator check**: tests/integration/test_pytest_plugin.py:178-184 is comments plus `pass`, and lines 194 and 216 are `assert True`; none of the three can fail. The class TestPluginDiscoveryProvenance that the recommendation mentions exists at line 47 of the same file.

#### L18. Assertion ends in `or True`, so the auto-marker test can never fail
- **File**: `tests/integration/test_pytest_plugin.py:206`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-3#4`)
- **Evidence**:
  ```python
  assert "integration" in markers or True  # Auto-marker should be applied
  ```
- **Why this matters**: test_auto_markers_applied claims to check that the plugin adds the integration marker to tests under an integration folder. The `or True` makes the assertion true whatever the marker list holds, so removing the auto-marker code would not fail it. Two autouse guards (tests/sweep/conftest.py:26-28 and tests/run_ledger/conftest.py) are written around that auto-marker behaviour, so it is relied on.
- **Recommendation**: Drop `or True` and assert the marker is present.
- **Orchestrator check**: tests/integration/test_pytest_plugin.py:206 reads `assert "integration" in markers or True`, which is always true. The auto-marker code exists at src/superclaude/pytest_plugin.py:221-222, and tests/sweep/conftest.py:26-31 and tests/run_ledger/conftest.py:14-16 are written around it, as the finding says.

#### L19. Marker contract test reads the real home folder
- **File**: `tests/issue_watch/test_marker_contract.py:24`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: medium; id `tests-3#15`)
- **Evidence**:
  ```python
  "installed ~/.claude": Path.home() / ".claude",
  ```
- **Why this matters**: The test reads the skill files installed under the developer's real ~/.claude when they exist and asserts they hold the claim marker. A developer whose installed copy is older than the source gets a failing repository test for a reason outside the repository, while CI (no installed copy) never runs that branch. The docstring says this is intended, but the result still depends on machine state.
- **Recommendation**: Move the installed-copy check to the doctor or install verification command and keep the test to the tracked copies.
- **Orchestrator check**: tests/issue_watch/test_marker_contract.py:22-25 and 34-39 read the skill files under the real home folder's .claude when they exist and assert the marker is in them, so an old installed copy fails a repository test. The module docstring (lines 6-7) states this is intended; whether CI has an installed copy cannot be seen from the repository.

#### L20. Privacy check depends on an untracked file and never runs in a clean checkout
- **File**: `tests/org_rulesets/test_page.py:137`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-3#14`)
- **Evidence**:
  ```python
  @pytest.mark.skipif(
  ```
- **Why this matters**: test_no_real_private_repo_name_is_written_in_a_tracked_file reads its list of names from .dev/issues/838/issue-summary.md (line 13), which is not tracked (git ls-files returns nothing for that folder). In CI and in any fresh checkout the file is absent, so the check that no private repository name is committed is skipped everywhere except on the one machine that holds the file.
- **Recommendation**: State in the test docstring that it is a local-only check, or replace it with a tracked check that does not need the names (for example an allow-list of the synthetic names).
- **Orchestrator check**: tests/org_rulesets/test_page.py:13 points at .dev/issues/838/issue-summary.md and lines 137-139 skip the test when it is absent. `git ls-files .dev/issues/838` prints nothing and the file is absent in this checkout too, so the check that no private repository name is committed is skipped wherever the file was not placed by hand.

#### L21. Conflict detection test asserts a length is at least zero
- **File**: `tests/pipeline/test_dataflow_pass.py:169`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-3#7`)
- **Evidence**:
  ```python
  assert len(output.contracts) >= 1 or len(output.conflicts) >= 0
  ```
- **Why this matters**: A length is never negative, so the second half is always true and the whole assertion cannot fail. test_conflicts_detected and its comment (a scope mismatch between D4.1 and D5.1) say a conflict is found, yet an empty conflict list passes.
- **Recommendation**: Assert len(output.conflicts) >= 1, or name the expected conflict.
- **Orchestrator check**: tests/pipeline/test_dataflow_pass.py:169 is `assert len(output.contracts) >= 1 or len(output.conflicts) >= 0`; the second half is always true, so test_conflicts_detected (line 157) passes with an empty conflict list although its comment at line 167 names a scope mismatch.

#### L22. Performance tests fail on a 50 ms wall-clock limit measured on a shared runner
- **File**: `tests/pipeline/test_gate_performance.py:95`
- **Category**: tests
- **Source**: claude-only, verifier uncertain (reviewer grade: low, confidence: medium; id `tests-3#10`)
- **Evidence**:
  ```python
  assert median < 50.0, (
  ```
- **Why this matters**: The test times ten real calls and fails if the median is 50 ms or more. test_gate_performance_deterministic (lines 129-137) allows only one of twenty calls to reach 50 ms. CI runs four test processes side by side (tests/conftest.py:97), so a busy runner can fail these with no code change.
- **Recommendation**: Keep the limit but move these tests to a lane that runs alone, or raise the limit well above the measured time and report the measurement.
- **Orchestrator check**: The lines are as cited: tests/pipeline/test_gate_performance.py:95 fails on a median of 50 ms or more over ten real calls and lines 129-137 allow one slow call in twenty; CI runs the suite in parallel (.github/workflows/test.yml:122 uses `-n auto`, and the comment at tests/conftest.py:97 says four processes). Whether this can really fail depends on how long the call takes on the runner, which cannot be established without running it; the reviewer reports no observed failure.

#### L23. Release gate tests assert only inside an if, so they pass when nothing is detected
- **File**: `tests/pipeline/test_release_gate_validation.py:40`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `tests-3#2`)
- **Evidence**:
  ```python
  if output.has_blocking_violations:
      # Verify blocking condition
      for v in output.release_gate_violations:
          assert not v.accepted, "Unresolved violations must block"
  ```
- **Why this matters**: test_silent_corruption_blocks_progression says the pipeline refuses to advance with unresolved silent corruption, but every assertion sits under an if that is true only when a violation was found. If the detector stops finding the violation, the body is skipped and the test still passes. test_acceptance_unblocks_progression at lines 62-68 has the same shape.
- **Recommendation**: Assert output.has_blocking_violations is True before the loop in both tests, so a detector that finds nothing fails them.
- **Orchestrator check**: tests/pipeline/test_release_gate_validation.py:40-43 and 62-68 hold every assertion under `if output.has_blocking_violations`, so both tests pass when nothing is detected (tests/pipeline/test_combined_m2_pass.py:130 has the same shape). Lowered from medium because the blocking flag itself is asserted without a condition in tests/pipeline/test_fmea_promotion.py:51, 133, 178 and 185; what is unchecked is only that the combined pass detects this scenario.

#### L24. Exit-criteria test reads a hardcoded absolute path of another machine and always skips
- **File**: `tests/pipeline/test_release_gate_validation.py:132`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-3#3`)
- **Evidence**:
  ```python
  if not os.path.isdir(base):
  ```
- **Why this matters**: The variable base on line 130 is an absolute path under /config/workspace that exists on no current checkout and is not derived from the repository root. The test test_all_deliverable_types_present therefore skips on every run and checks nothing. It is also outside tmp_path and outside the repository.
- **Recommendation**: Delete the test, or point it at a tracked folder computed from the file's own location.
- **Orchestrator check**: tests/pipeline/test_release_gate_validation.py:130-135 uses a hardcoded absolute path under /config/workspace and skips when it is not a folder; on this machine /config/workspace exists but the cited artifacts folder does not, so the test skips here. 'Exists on no current checkout' cannot be proven from the repository, but the path is not derived from the repository root, so the test only runs on a machine that happens to hold that old folder.

#### L25. Runtime-checkable test is true for every Protocol class
- **File**: `tests/pipeline/test_trailing_gate.py:551`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-3#9`)
- **Evidence**:
  ```python
  assert hasattr(TrailingGatePolicy, "__protocol_attrs__") or hasattr(
  ```
- **Why this matters**: The second name checked, _is_runtime_protocol, is a class attribute of typing.Protocol itself (value False until the runtime_checkable decorator sets it True), so hasattr is true for any Protocol subclass. test_protocol_is_runtime_checkable would still pass if the decorator were removed.
- **Recommendation**: Assert TrailingGatePolicy._is_runtime_protocol is True, or rely on an isinstance check against a conforming class.
- **Orchestrator check**: tests/pipeline/test_trailing_gate.py:551-553 only checks that the attribute _is_runtime_protocol exists; the Python 3.10 standard library sets it to False on the Protocol base class (typing.py:1547) and the decorator sets it True (typing.py:1733), so the check holds for any Protocol class. The real class is decorated (src/superclaude/cli/pipeline/trailing_gate.py:241), and the isinstance test next to it (test_trailing_gate.py:566) would raise if the decorator were removed, so the behaviour is still covered by the neighbouring test.

#### L26. Edge case 16 test claims the missing base branch halt is documented but passes on the word 'behind' anywhere in the skill
- **File**: `tests/pr_submit/test_edge_cases.py:267`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-2#7`)
- **Evidence**:
  ```python
  assert "Wrong origin" in text or "behind" in text or "wrong-owner" in text
  ```
- **Why this matters**: The name and docstring (lines 262-263) say a --base branch absent on the fork leads to a halt that is documented in the skill. None of the three accepted strings is about a missing base branch, and `behind` is a common word, so the test passes whether or not that halt is described.
- **Recommendation**: Assert the sentence of SKILL.md that describes the missing base branch halt, or rename the test to what it checks.
- **Orchestrator check**: tests/pr_submit/test_edge_cases.py:262-267: the name and docstring claim the missing --base branch halt is documented, but the only assertion is `"Wrong origin" in text or "behind" in text or "wrong-owner" in text`; a search of the skill's SKILL.md finds `behind` on lines 268, 269, 346, 350, 351 and 413, so the test passes regardless of any base-branch text.

#### L27. Test named for session close and resume neither closes a session nor resumes one
- **File**: `tests/pr_submit/test_monitor_arm.py:46`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-2#8`)
- **Evidence**:
  ```python
  def test_t230_session_close_midpoll_is_resumable():
  ```
- **Why this matters**: The body runs the skill once, asserts the state is S2_CLASSIFY, and asserts that the argument parser accepts --resume with a path ending in .jsonl. No interruption is simulated and nothing is rebuilt from a run log, so a broken resume path would not fail this test. The docstring admits this; the test id in reports still reads as coverage of T-230.
- **Recommendation**: Rename it to say it checks the mid-poll state and the --resume flag, and point T-230 at the crash recovery tests that do the rebuild.
- **Orchestrator check**: tests/pr_submit/test_monitor_arm.py:46-60 runs run_skill once, asserts the state is S2_CLASSIFY, and asserts parse_args accepts --resume with a .jsonl path; no interruption or rebuild from a run log happens. The docstring at lines 49-53 states this limit openly, so this is a naming issue only.

#### L28. Shared fake process records its call index after releasing the lock, so concurrent starts can record the wrong index
- **File**: `tests/review/decide/eval/fixtures/runner_fakes.py:148`
- **Category**: concurrency
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: medium; id `tests-1#18`)
- **Evidence**:
  ```python
  self.index = len(fakes.calls) - 1
  ```
- **Why this matters**: The call is appended and the start event recorded under fakes.lock (lines 140-147), but self.index is read from len(fakes.calls) after the lock is released. When two fake processes start at the same time on different threads, the second append can land before the first thread reads the length, so both record the same index and one end event is filed under the wrong call. tests/review/decide/eval/test_runner.py lines 515-517 look up (end, index) pairs to prove ordering, and would then raise ValueError or compare the wrong event, giving an intermittent failure unrelated to the product.
- **Recommendation**: Set self.index inside the with fakes.lock block, next to the events.append call.
- **Orchestrator check**: tests/review/decide/eval/fixtures/runner_fakes.py:140-147 appends under fakes.lock but line 148 reads len(fakes.calls) - 1 after the lock is released; start() runs from thread pools (src/superclaude/cli/review/decide/eval/runner.py:796), so two starts can record the same index and tests/review/decide/eval/test_runner.py:515-517 would then raise or compare the wrong event. Test-only fake with a narrow window, so low.

#### L29. Test named process.py is unchanged only looks at uncommitted edits, so it cannot fail in CI and fails for a developer with work in progress
- **File**: `tests/review/decide/eval/test_runner.py:1355`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-1#16`)
- **Evidence**:
  ```python
  ["git", "diff", "--stat", "--", "src/superclaude/cli/pipeline/process.py"],
  ```
- **Why this matters**: git diff with no revision compares the working tree with the index. In CI the checkout is clean, so the output is always empty and the test passes even if a commit rewrote process.py; the section comment at line 1347 says the file is reused, never edited, which this does not check. On a developer machine any unstaged edit to that file fails this unrelated eval test.
- **Recommendation**: Pin a sha256 of the file (as other tests in this folder do for data files) or diff against a named base commit, or delete the test.
- **Orchestrator check**: tests/review/decide/eval/test_runner.py:1354-1358 runs git diff --stat with no revision, which compares the working tree with the index only. On a clean checkout it is always empty, and an unstaged local edit to process.py fails it; the heading at line 1347 claims more than is checked.

#### L30. Seven guard tests for the unattended feature now skip forever because the feature is already merged
- **File**: `tests/skills/test_implement_unattended.py:876`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-2#3`)
- **Evidence**:
  ```python
  pytest.skip("the unattended feature is already in the merge base")
  ```
- **Why this matters**: The module-scoped fixture `base` skips when the feature script exists at the merge base of HEAD with origin/integration or origin/master. In this checkout both origin/integration and origin/master hold src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py, so every test that takes `base` (lines 920, 938, 945, 962 and their parameter rows) is skipped on every branch from now on. They add skip noise and their allowed-edit tables (_EDITS, _NO_REMOVAL, _SCANNED) are dead data.
- **Recommendation**: Delete the `base` fixture, the tests that use it and the tables only they read; keep the self-tests of the helper functions only if the helpers are still used.
- **Orchestrator check**: tests/skills/test_implement_unattended.py:873-876 skips when the feature script is in the merge base, and git cat-file shows unattended_report.py present at the merge base with both origin/integration (46dd933c7) and origin/master (cac782927), so the four tests taking `base` (lines 920, 938, 945, 962) skip here. Two overstatements: that is 4 test functions and 15 parameter cases, not seven; and _EDITS is not dead data, because the non-skipped self-tests at lines 969 and 988 read it through _check_edits_not_stale (line 958) and _check_pre_change (line 902). Only _SCANNED and _NO_REMOVAL are read solely by skipped tests. The skip is intended by the comment at lines 874-875.

#### L31. Lock test asserts a wall-clock window of 1.5 to 4 seconds
- **File**: `tests/skills/test_issue_jev_trial.py:283`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: medium; id `tests-2#9`)
- **Evidence**:
  ```python
  assert 1.5 < time.monotonic() - start < 4
  ```
- **Why this matters**: The test waits for a real lock timeout of about two seconds and fails if the call takes four seconds or more. On a loaded machine or a parallel test run the upper bound can be exceeded with correct code, and the test always costs two real seconds.
- **Recommendation**: Inject the wait limit or the clock so the test can use a short limit and assert only the outcome and a lower bound.
- **Orchestrator check**: tests/skills/test_issue_jev_trial.py:276-283 holds the lock and asserts `1.5 < elapsed < 4`; the product waits LOCK_SECONDS = 2 (src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:64, loop at lines 307-316 with 0.02 s sleeps), so the test always costs about two real seconds and has a two-second margin. That the upper bound is actually exceeded on a loaded machine is plausible but not shown by anything in the repository.

#### L32. The soft timing check meant to survive a loaded CI host can never fire because a stricter check runs first
- **File**: `tests/swarm/test_imm3_parallel.py:143`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-1#13`)
- **Evidence**:
  ```python
  assert elapsed < _SOFT_BUDGET_SEC
  ```
- **Why this matters**: The comment at lines 68-71 says the 1.0 second soft budget exists for a heavily loaded CI host where the 0.4 ratio might flake. The hard assertion elapsed < 0.64 at line 135 runs before it, so on such a host the test already failed; whenever line 143 is reached it is true. The test stays dependent on wall-clock time with only 0.24 seconds of slack over four 0.4 second sleeps, and the overlap test at line 146 already proves parallelism without a clock budget.
- **Recommendation**: Keep the interval-overlap test as the proof of parallelism and make the wall-clock test assert only elapsed < sequential time (1.6 seconds), or drop the dead soft assertion.
- **Orchestrator check**: tests/swarm/test_imm3_parallel.py:135 asserts elapsed < 0.64 (line 66: 4 * 0.4 * 0.4) before line 143 asserts elapsed < 1.0, so line 143 can never be the one that fails, which contradicts the comment at 68-71. The slack is 0.24 seconds over one 0.4 second parallel sleep.

#### L33. Test named for write_manifest never calls it, duplicates an earlier test, and creates a fixed-name folder outside tmp_path
- **File**: `tests/swarm/test_output_confinement.py:243`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-1#20`)
- **Evidence**:
  ```python
  def test_write_manifest_rejects_symlinked_output_dir_escape(
  ```
- **Why this matters**: The body calls only confine_path on a symlink that points outside the root (line 266), which is the same case test_confine_path_rejects_symlink_escape covers at lines 97-110; write_manifest is not exercised, so a manifest writer that skipped confinement would still pass. The docstring says it hands in a missing output_dir, but the folder is created at line 257. Both tests create a fixed-name folder in tmp_path.parent (lines 103 and 256), a directory shared by every test of the session.
- **Recommendation**: Call the manifest writer with the symlinked folder and expect OutputConfinementError, and create the outside target with tmp_path_factory.mktemp.
- **Orchestrator check**: tests/swarm/test_output_confinement.py:243-271 never calls write_manifest; its only check is confine_path on a symlink at line 266, the same case as lines 97-110. The docstring speaks of a missing output_dir while line 257 creates the target, and lines 103 and 256 create fixed-name folders in tmp_path.parent.

#### L34. Merge lazy-import test still turns an ImportError into a skip although the merge module has shipped
- **File**: `tests/swarm/test_reduce.py:495`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-1#10`)
- **Evidence**:
  ```python
  pytest.skip("merge module not yet implemented (T05.02)")
  ```
- **Why this matters**: src/superclaude/cli/swarm/merge.py exists, so the pre-T05.02 state the skip describes is over. If the default lazy import in reduce_wave3 breaks (renamed function, circular import), this test reports a skip instead of a failure, hiding the regression it was written to pin.
- **Recommendation**: Remove the try/except and let the ImportError fail the test.
- **Orchestrator check**: tests/swarm/test_reduce.py:486-495 turns ImportError from the default merge path into a skip. src/superclaude/cli/swarm/merge.py exists and defines mechanical_merge at line 50, and reduce.py:323 imports it lazily, so a broken import would now show as a skip.

#### L35. Atomic-write source guard reads state.py through a path relative to the current directory
- **File**: `tests/swarm/test_state.py:40`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-1#9`)
- **Evidence**:
  ```python
  state_module_src = Path("src/superclaude/cli/swarm/state.py").read_text(
  ```
- **Why this matters**: The test passes only when pytest is started from the repository root; from any other directory it fails with FileNotFoundError, which reads as a product failure. The same file already imports the module (line 26), so the path can be taken from the module itself.
- **Recommendation**: Read Path(superclaude.cli.swarm.state.__file__) or anchor on Path(__file__).
- **Orchestrator check**: tests/swarm/test_state.py:40-42 reads Path("src/superclaude/cli/swarm/state.py") relative to the current directory with no existence check, so it raises FileNotFoundError outside the repository root. Line 26 already imports the module, as the finding says.

#### L36. Test has no assertion and cannot fail
- **File**: `tests/swarm/test_uv_enforcement.py:68`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-1#11`)
- **Evidence**:
  ```python
  _ = SWARM_DIR.exists()
  ```
- **Why this matters**: test_swarm_dir_scan_runs_even_when_empty only evaluates a boolean and discards it. Its docstring says the guard must be exercised so it cannot silently no-op, but the scan function is not called here. Relatedly _iter_swarm_sources (lines 45-46) returns an empty list when the folder is missing, so the real scan test at line 72 would pass with nothing scanned if the package moved.
- **Recommendation**: Replace the body with assert SWARM_DIR.is_dir() and assert _iter_swarm_sources(), now that the package exists.
- **Orchestrator check**: tests/swarm/test_uv_enforcement.py:59-68 has a body of one line, _ = SWARM_DIR.exists(), with no assertion and no call to the scan. Lines 45-46 return an empty list when the folder is missing, so the scan test at line 72 would pass with nothing scanned.

#### L37. Shared Orca fake skips its argument check if the checker is renamed
- **File**: `tests/sweep/conftest.py:157`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-3#18`)
- **Evidence**:
  ```python
  check = getattr(probes, "check_orca_argv", None)
  ```
- **Why this matters**: The fake that every sweep test uses looks up the real argument checker by name and runs it only if found; the comment says the checker was to be added by a later item. The checker exists now (src/superclaude/cli/sweep/probes.py:351). If it is renamed or removed, the fake quietly stops checking arguments and every sweep test keeps passing. Line 164 has the same fallback for the result class.
- **Recommendation**: Call probes.check_orca_argv and probes.OrcaResult directly so a rename fails at once.
- **Orchestrator check**: tests/sweep/conftest.py:157-159 looks up check_orca_argv with getattr and skips the check when it is missing, and line 164 does the same for OrcaResult; both exist now (src/superclaude/cli/sweep/probes.py:351 and 193). 'Every sweep test keeps passing' is overstated: a rename would fail the tests that call probes.check_orca_argv directly (tests/sweep/test_probes_allowlist.py:461, 467, 534, tests/sweep/test_cli_contract.py:1313, tests/sweep/test_readonly.py:570), so only the fake's own argument checking would stop silently.

#### L38. The probe sequence in the threshold bracket model is computed and never read
- **File**: `tests/troubleshoot/_procedures.py:369`
- **Category**: dead-code
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-2#12`)
- **Evidence**:
  ```python
  seq = [n, n - 2, n - 4, n - 6]
  ```
- **Why this matters**: `seq` is built, extended at line 371 when no probe passed, and then never used: the rest of the function works on every key of `results`. The second argument `n` therefore has no effect on the returned bracket, so the rule the list stands for (which sizes are probed, and the extension to n-12) is not modelled and not tested by tests/troubleshoot/test_threshold_bracket.py.
- **Recommendation**: Either restrict the result to the keys in `seq` and test the extension, or delete `seq` and the `n` parameter.
- **Orchestrator check**: tests/troubleshoot/_procedures.py:369-371 builds and extends `seq`, and lines 372-389 never read it; every later expression iterates over `results`, so the parameter `n` cannot change the returned value. tests/troubleshoot/test_threshold_bracket.py:33 passes n but none of its three cases can detect this.

#### L39. The test copy of the cosmetic-loop counter never resets on a Bash call and does not exempt job-*.md, against the skill text
- **File**: `tests/troubleshoot/_procedures.py:403`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `tests-2#2`)
- **Evidence**:
  ```python
  if tool in {"ls", "Write"} or tool.startswith("Bash"):
  ```
- **Why this matters**: Every call whose tool starts with Bash is skipped here, so the later branch at line 411 (tool in {"Read", "Bash"} and path outside the output folder resets the count) can never see a Bash call. The skill says the counter resets on a source or artifact Read or a Bash inspection, and lists job-*.md among the exempt reads (src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md line 544); the exempt pattern at line 396 has job-*.log but not job-*.md. The one test (tests/troubleshoot/test_cosmetic_counter.py) uses a log with no Bash line and no job-*.md line, so it passes while the model disagrees with the rule it is the acceptance test for.
- **Recommendation**: Let a Bash call on a path outside the output folder reset the count, add job-*.md to the exempt pattern, and add one Bash line and one job-*.md line to fixtures/counters/cosmetic-log.txt.
- **Orchestrator check**: tests/troubleshoot/_procedures.py:403 skips every call whose tool starts with Bash, so the Bash half of the reset branch at line 411 is unreachable, and the exempt pattern at line 396 has job-*.log but no job-*.md, while SKILL.md:544 lists job-*.md as exempt and says a Bash inspection resets the counter; fixtures/counters/cosmetic-log.txt (19 lines) has no Bash line and no job-*.md line. Lowered to low because the faulty code is a test-only model, not shipped code, and is not on a critical path.

#### L40. Skip guards and docstrings still describe the troubleshoot hardening references as not landed, and claim the repository has no xfail
- **File**: `tests/troubleshoot/backtest/_impl_guard.py:6`
- **Category**: docs
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-2#10`)
- **Evidence**:
  ```python
  ``importorskip`` (nothing to import) and never ``xfail`` (zero occurrences in this repo; SKIP is the
  ```
- **Why this matters**: All five references the guards test for exist under src/superclaude/skills/sc-troubleshoot-protocol/refs/, so every requires_impl_ref skip condition is now permanently false and points at finished work. The text is stale in three places: this docstring says xfail has zero occurrences (it is used in tests/skills/test_implement_commit_rules.py lines 284 and 391, tests/skills/test_workflow_remediation.py line 4121 and tests/pr_submit/test_planted_instruction.py line 130); test_catch_rate_aggregation.py line 9 says today's state is not_run and line 49 says complete is unreachable, while the live path now yields complete.
- **Recommendation**: Remove the skip guards (or keep one existence assertion), delete the not_run branch comments, and correct the three stale statements.
- **Orchestrator check**: All reference files the guards test for exist under src/superclaude/skills/sc-troubleshoot-protocol/refs/ (runtime-entrypoint-verification, unmask-and-sweep, contract-enumeration, effective-input-proof, plus the two foundation files), so the skip conditions in tests/troubleshoot/backtest/_impl_guard.py:30-57 are false. The docstring at _impl_guard.py:6 says xfail has zero occurrences, but pytest.mark.xfail is at tests/skills/test_implement_commit_rules.py:284 and :391, tests/skills/test_workflow_remediation.py:4121 and tests/pr_submit/test_planted_instruction.py:130; test_catch_rate_aggregation.py:9, :49 and :130 still describe the not-landed state. Small correction: the five escapes map to four distinct reference files, not five.

#### L41. Five shared fixtures and markers are defined and never used
- **File**: `tests/troubleshoot/backtest/conftest.py:21`
- **Category**: dead-code
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-2#11`)
- **Evidence**:
  ```python
  def replay_scratch_root() -> Iterator[Path]:
  ```
- **Why this matters**: A search of all of tests/ finds no user of replay_scratch_root or catch_rate_output_dir (both of this file), of tmp_skill_dir or mock_monitor in tests/pr_submit/conftest.py (test_monitor_arm.py defines its own recorder and names mock_monitor only in a docstring), or of requires_hardening_impl in _impl_guard.py. The pr_submit conftest docstring (lines 3-6) advertises mock_monitor and tmp_skill_dir as provided fixtures; tmp_skill_dir also takes a monkeypatch argument it does not use.
- **Recommendation**: Delete the five unused names and the docstring lines that advertise them.
- **Orchestrator check**: A search of all of tests/ for replay_scratch_root, catch_rate_output_dir, tmp_skill_dir, mock_monitor and requires_hardening_impl finds only their definitions (tests/troubleshoot/backtest/conftest.py:21 and :41, tests/pr_submit/conftest.py:63 and :85, _impl_guard.py:32), the conftest docstring at lines 5-6, and a docstring mention at test_monitor_arm.py:17. tmp_skill_dir takes monkeypatch at line 85 and never uses it.

#### L42. Backtest teardown runs git worktree prune on the real shared repository
- **File**: `tests/troubleshoot/backtest/git_replay.py:235`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: medium; id `tests-2#13`)
- **Evidence**:
  ```python
  ["git", "worktree", "prune"],
  ```
- **Why this matters**: The replay tests add a real worktree to the repository the tests run from and, on teardown, run `git worktree prune` there. Prune removes the record of every worktree whose folder is missing at that moment, not only the test's own, so a run can drop another session's record when its folder is temporarily absent (an unmounted or mid-move checkout). The tests also depend on five pinned commits being present in the real history and skip otherwise. The comment at lines 206-208 promises that only the test's own worktree is touched, which holds for unlock and remove but not for prune.
- **Recommendation**: Drop the prune call (remove --force already deletes the record of the test's own worktree) or replay in a throwaway clone under tmp_path.
- **Orchestrator check**: tests/troubleshoot/backtest/git_replay.py:233-241 runs `git worktree prune` with cwd set to the real repository root (_repo_anchor, lines 120-142, uses git rev-parse --show-toplevel), and prune is repository-wide, not limited to the test's own worktree. Two limits on the claim: harm needs another worktree's folder to be missing at that moment, which is a runtime state nothing in the repository shows; and the comment at lines 206-208 speaks only of the unlock step, so it does not make a promise about prune (the docstring at lines 165-167 says openly that prune always runs).

#### L43. Backtest tests end by asserting fields of an object they built on the line above
- **File**: `tests/troubleshoot/backtest/test_backtest_e1.py:75`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-2#5`)
- **Evidence**:
  ```python
  assert result.verdict == VERDICT_MISS and result.negative_witness is True
  ```
- **Why this matters**: `result` is built at lines 67-74 with verdict=VERDICT_MISS and negative_witness=True, so this assertion only reads back two constructor arguments and cannot fail. The same closing lines are in tests/troubleshoot/backtest/test_backtest_e3.py lines 92-100. A reader takes it for a verdict check; the real check is the two assertions above it.
- **Recommendation**: Delete the constructed result and its assertion in both files.
- **Orchestrator check**: tests/troubleshoot/backtest/test_backtest_e1.py:67-75 builds EscapeResult(verdict=VERDICT_MISS, negative_witness=True) and then asserts those two fields; test_backtest_e3.py:92-100 does the same. Both assertions only read back constructor arguments; the real checks are the assertions above them (e1 lines 62-65, e3 lines 85-91).

#### L44. The 'new gate catches' backtest checks pass on almost any text, for example any file containing the word runtime
- **File**: `tests/troubleshoot/backtest/test_backtest_e1.py:88`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-2#6`)
- **Evidence**:
  ```python
  assert "--file" in text or "runtime" in low or "entrypoint" in low, (
  ```
- **Why this matters**: The file under test is runtime-entrypoint-verification.md, and the check passes if it contains `runtime` or `entrypoint` anywhere, so the claimed catch mechanism (a local path handed to the cloud-only --file flag) could be deleted from the reference and the test would still pass. test_backtest_e3.py line 111 has the same shape (`warn` or `advisory` or `continue`). These tests are the only evidence behind the reported catch rate.
- **Recommendation**: Assert the specific sentence or marker that states the catch rule, with `and` between required parts, or name the test as a presence check only.
- **Orchestrator check**: tests/troubleshoot/backtest/test_backtest_e1.py:88 passes on `runtime` or `entrypoint` anywhere in a file named runtime-entrypoint-verification.md, and test_backtest_e3.py:108 and :111 accept `swept` and any of warn/advisory/continue. One overstatement: these tests are not the evidence behind the catch rate; the rate is derived from whether the reference file exists (test_catch_rate_aggregation.py:61-64), and line 85 of e1 does require the specific phrase `negative witness`.

#### L45. Catch-rate collection test compares a value with the same expression that produced it
- **File**: `tests/troubleshoot/backtest/test_catch_rate_aggregation.py:107`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-2#4`)
- **Evidence**:
  ```python
  assert rec.verdict == (VERDICT_CATCH if ref_present else VERDICT_MISS)
  ```
- **Why this matters**: `rec` comes from _collect_escape_results in the same file (lines 61-90), which sets the verdict to CATCH exactly when the reference file exists; the test then recomputes that same file-exists check and compares. The two sides are always equal, so the five parameter rows cannot fail. The second assertion (wave) likewise compares a field copied from the same tuple.
- **Recommendation**: Remove the test, or assert something not derived from the same expression (for example that all five references exist now that they have landed, so the status is `complete`).
- **Orchestrator check**: tests/troubleshoot/backtest/test_catch_rate_aggregation.py:61-90 sets verdict to CATCH exactly when (HARDENING_REFS / _ESCAPE_REFS[id]).exists(), and lines 106-107 recompute the same exists() call and compare, so the assertion cannot fail; line 108 compares wave with the value copied from the same escape object at lines 73 and 84.

#### L46. Reflexion tests with no assertion, and one that asserts True
- **File**: `tests/unit/test_reflexion.py:35`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-3#6`)
- **Evidence**:
  ```python
  reflexion.record_error(error_info)
  ```
- **Why this matters**: test_record_error_basic (line 23), test_record_error_with_solution (line 37) and test_reflexion_memory_persistence (line 98) call record_error and assert nothing, so they only prove that no exception is raised. The persistence test never reads the memory folder it is named after. test_reflexion_with_real_exception ends with `assert True` at line 183.
- **Recommendation**: After record_error, read solutions_learned.jsonl in the redirected folder and assert the recorded entry is there.
- **Orchestrator check**: tests/unit/test_reflexion.py:23-35, 37-48 and 98-109 call record_error and assert nothing, the persistence test never reads the folder it was given, and line 183 is `assert True`. record_error writes solutions_learned.jsonl (src/superclaude/pm_agent/reflexion.py:131-132), so a real check was available.

#### L47. Pollution fingerprint test depends on the local date and on test order
- **File**: `tests/unit/test_reflexion_pollution_guard.py:50`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: medium; id `tests-3#16`)
- **Evidence**:
  ```python
  today = datetime.now().strftime("%Y-%m-%d")
  ```
- **Why this matters**: The test fails when docs/mistakes holds a file named for today's local date. It runs at whatever point the scheduler gives it, so it sees only files written by tests that ran before it in the same process, and a run that crosses midnight looks for the wrong date. A real mistake file a developer adds today with the name pattern test_*-<date>.md also fails it. The session snapshot in tests/conftest.py:121 already covers the same risk without these limits.
- **Recommendation**: Delete this test and rely on the session snapshot fixture.
- **Orchestrator check**: tests/unit/test_reflexion_pollution_guard.py:50-52 builds today's local date and fails on any docs/mistakes file matching test_*-<date>.md or unknown-<date>.md, and it only sees what earlier tests in the same process wrote; the session check at tests/conftest.py:121-172 covers the same risk. The risk is narrower than stated: lines 47-48 skip the test when docs/mistakes does not exist, and that folder is absent and untracked in this checkout.

#### L48. Usage tracking test asserts only if the attribute exists
- **File**: `tests/unit/test_token_budget.py:55`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `tests-3#8`)
- **Evidence**:
  ```python
  if hasattr(manager, "used"):
  ```
- **Why this matters**: Both assertions of test_token_usage_tracking are guarded by hasattr checks on `used` and `remaining`. If the class lacks them, or loses them later, the test runs no assertion and passes.
- **Recommendation**: Assert the attributes unconditionally, or delete the test if the class has no usage tracking.
- **Orchestrator check**: tests/unit/test_token_budget.py:55-59 guards both assertions with hasattr. Today both attributes exist (src/superclaude/pm_agent/token_budget.py:46 and 71-74), so the assertions do run now; the weakness is only that a later loss of either attribute would pass silently.

### 💬 Nits (style, naming, comments)

#### N1. Helper docstring says it runs python -m superclaude while the code runs the console script
- **File**: `tests/cli/eval/test_exit_codes.py:138`
- **Category**: docs
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: nit, confidence: high; id `tests-1#5`)
- **Evidence**:
  ```python
  Uses ``sys.executable -m superclaude`` to avoid depending on the
  ```
- **Why this matters**: Line 145 builds the command from SUPERCLAUDE_BIN, the installed console script, and the docstring at lines 64-65 of the same file says python -m superclaude fails because the package has no __main__. The two docstrings in one file contradict each other.
- **Recommendation**: Reword the _run_eval docstring to say it runs the console script.
- **Orchestrator check**: tests/cli/eval/test_exit_codes.py:138-139 says the helper uses sys.executable -m superclaude, line 145 builds the command from SUPERCLAUDE_BIN, and lines 64-65 say python -m superclaude fails. The docstring is wrong.

#### N2. Second half of the assertion can never matter
- **File**: `tests/sweep/test_probes_allowlist.py:1575`
- **Category**: style
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: nit, confidence: high; id `tests-3#19`)
- **Evidence**:
  ```python
  assert elapsed == 90.0 and elapsed < 120
  ```
- **Why this matters**: Once elapsed equals 90.0 it is below 120, so the second comparison adds nothing. The test name speaks of finishing under 120 s while the real check is exactly 90 s.
- **Recommendation**: Keep `assert elapsed == 90.0` and say 90 s in the name, or keep only the bound.
- **Orchestrator check**: tests/sweep/test_probes_allowlist.py:1575 is `assert elapsed == 90.0 and elapsed < 120`; the second comparison is implied by the first, and the test name at line 1560 speaks of 120 s while the real check is exactly 90 s.

## Architectural / Cross-Cutting Observations

These were written by the reviewer agents and were NOT re-checked by a second agent.

- **Guards that wait for task T04.10 are dead: every name they wait for already exists** (dead-code, reviewer grade low, chunk tests-1). _new_run_id, _run_one_spec, _compute_run_stats and the three RUN_*_EXIT_CODE constants are all defined in src/superclaude/cli/eval/commands.py (lines 576-583, 1324, 1414, 1487). The helper functions that skip when they are missing, and the docstrings that say Skipped until T04.10 wires the run-loop closure, describe a state that ended. They add about 150 lines of skip plumbing and make it hard to see which skips are real (the three permanent ones reported above). Recommendation: Delete the T04.10 probes and their docstring paragraphs; keep only skips whose condition can still be true. Files: `tests/cli/eval/test_exit_codes.py`, `tests/cli/eval/test_retention_policy.py`, `tests/cli/eval/test_no_mcp_skip.py`, `tests/cli/eval/test_no_pty_exclusion.py`, `tests/cli/eval/test_single_command.py`
- **Several tests check the checkout's own recorded data or git state and skip when it is absent** (tests, reviewer grade low, chunk tests-1). These read .dev/reflect run folders, .dev requirement files, a git tag or a snapshot folder from the working checkout and skip when it is missing. They are honest about the reason, but their result depends on what happens to be on disk (a shallow clone, a trimmed archive, a new recorded run), not on the code, and a skip in CI would go unnoticed. Recommendation: Have CI fail when any of these named tests is skipped, or copy the small inputs they need into tests fixtures. Files: `tests/review/test_review_manifest.py`, `tests/cli/reflect/test_shadow_exit_script.py`, `tests/cli/reflect/test_verdict_replay_script.py`, `tests/review/decide/eval/test_report.py`, `tests/cli/test_install_retired_files.py`, `tests/cli/test_estimate_registered.py`, `tests/review/test_reflect_cluster_pairs.py`
- **Credential-shaped strings in a scanner test (location only, values not copied)** (security, reviewer grade nit, chunk tests-1). Lines 16, 43, 66, 71, 88, 91 and 106 hold strings shaped like API keys or tokens. They are inputs for the credential scanner under test and were not verified as live or dead; no other file in the four folders matched the common key patterns that were searched (sk-, ghp_, github_pat_, AKIA, private key headers, tvly-, xox, JWT). Recommendation: Confirm the strings are invented and, if a secret scanner runs on the repository, allowlist this file by path. Files: `tests/audit/test_credential_scanner.py`
- **Wall-clock sleeps and timing budgets across the eval and swarm tests** (tests, reviewer grade low, chunk tests-1). Grep found about 40 time.sleep calls in test modules, some used as the proof itself (for example a 0.4 second wait to show a detached child did not write, or a 0.6 second wait to show a log stopped growing). Only test_imm3_parallel.py was read closely enough to report; the others were seen only as grep hits or partial reads and may be sound. Recommendation: Review each sleep-as-proof site and replace it with an event or a polled condition with a generous timeout. Files: `tests/swarm/test_imm3_parallel.py`, `tests/cli/eval/test_orchestrator.py`, `tests/cli/eval/test_disk_budget.py`, `tests/cli/eval/test_signal_handling.py`, `tests/review/decide/eval/test_proxy.py`, `tests/cli/test_codegraph_session_start_hook.py`
- **Most of tests/troubleshoot checks Python models that live in the tests folder, not shipped code** (tests, reviewer grade medium, chunk tests-2). The troubleshoot skill is Markdown. _procedures.py and _assertions.py re-implement its rules in Python by hand, and the tests assert on those re-implementations and on fixtures written for them. A change to the skill text does not fail these tests, and the models have already drifted from the text (the cosmetic counter finding). The backtest catch rate is likewise derived from whether a reference file exists. Recommendation: Say in the module docstrings that these are models, and add text checks that tie each modelled rule to the sentence of the skill it copies, so a change on either side fails. Files: `tests/troubleshoot/_procedures.py`, `tests/troubleshoot/_assertions.py`, `tests/troubleshoot/test_cosmetic_counter.py`, `tests/troubleshoot/test_threshold_bracket.py`, `tests/troubleshoot/backtest/test_catch_rate_aggregation.py`
- **Several tests create files outside pytest's tmp_path** (tests, reviewer grade low, chunk tests-2). The E1 and E3 replay snippets call tempfile.mkdtemp in a child process and never remove the folder (test_backtest_e1.py line 42, test_backtest_e3.py line 48), so each run leaves a folder in the system temp directory. git_replay.checkout_worktree defaults to mkdtemp (line 184), test_release_testing_live_session.py uses /tmp/rt-live-test-<random> (line 100) and removes it by a glob in teardown, and two modules keep a per-process seed repository from mkdtemp removed at exit (test_issue_orca_worktree.py line 224, test_release_protocol.py line 322). Recommendation: Pass tmp_path (or a tmp_path_factory folder) into these helpers; in the replay snippets use a TemporaryDirectory block. Files: `tests/troubleshoot/backtest/test_backtest_e1.py`, `tests/troubleshoot/backtest/test_backtest_e3.py`, `tests/troubleshoot/backtest/git_replay.py`, `tests/skills/test_release_testing_live_session.py`, `tests/skills/test_issue_orca_worktree.py`, `tests/skills/test_release_protocol.py`
- **The oldest test files (pm_agent and early pipeline) hold most of the tests that cannot fail** (tests, reviewer grade low, chunk tests-3). Searches for `or True`, `assert True`, length-at-least-zero, hasattr guards and assertions under an if found hits almost only in these files. The newer folders (asks, sweep, issue_watch, hooks, vcs, observe) came up clean on the same searches. Recommendation: Give these six files one cleanup pass instead of fixing single lines. Files: `tests/unit/test_reflexion.py`, `tests/unit/test_token_budget.py`, `tests/integration/test_pytest_plugin.py`, `tests/pipeline/test_dataflow_pass.py`, `tests/pipeline/test_release_gate_validation.py`, `tests/pipeline/test_trailing_gate.py`
- **Skip conditions and fallbacks written for work that is now finished** (tests, reviewer grade low, chunk tests-3). tests/vcs/conftest.py:505-506 skips when the helper scripts folder 'does not exist yet' (it exists), tests/sweep/test_cli_contract.py:494-497 skips when a tracked fixture is missing, and the push-hook and sweep cases are listed as findings. Each one turns a later loss of that file or line into skipped tests instead of a failure. Recommendation: Turn each of these guards into an assertion. Files: `tests/hooks/test_launch_level_pre_push.py`, `tests/vcs/conftest.py`, `tests/sweep/test_cli_contract.py`, `tests/sweep/conftest.py`
- **Short wall-clock limits in tests that run four processes at a time** (tests, reviewer grade low, chunk tests-3). Besides the 50 ms limit reported above, tests/engine/test_schedule.py:192 allows 0.5 s, tests/engine/test_cli.py:119 allows 1.0 s and tests/asks/test_module_relay.py:520 allows 5 s for work on 2,000 real file appends. These measure real time and can fail on a loaded runner. I did not observe a failure; this is a risk note. Recommendation: Where the point is 'does not wait', assert on a fake clock or on the call that would block instead of on elapsed time. Files: `tests/pipeline/test_gate_performance.py`, `tests/engine/test_schedule.py`, `tests/engine/test_cli.py`, `tests/asks/test_module_relay.py`

## Coverage

- **tests-1**: 11 files read fully, 32 skimmed, 1 not read. Sampling audit, not a full read. Whole-scope searches were run for: skip, skipif, xfail and importorskip; constant or always-true assertions; except blocks that pass, continue or return; sleeps, clocks, sockets, home-directory and /home paths; /tmp and tempfile use; paths relative to the current directory; credential-shaped strings; duplicated test names per module or class (none found by an awk scan that covers top-level functions and methods one level deep); test modules that never reference the product; and tests that call a name they just monkeypatched (one hit, read and judged sound). Every reported finding was read at the cited lines in this session. No test was executed, so statements such as always skips rest on reading the guard and the product code, not on a run; the claim that a module-level pytest.skip becomes a collection error rests on known pytest behaviour and was not run. Not checked: mocks that replace the function under test beyond the monkeypatch scan, test-order dependence, name-versus-assertion contradictions outside the files listed as read or skimmed, and the content of fixture data files. The codegraph tools were not used, as the brief instructs.
- **tests-2**: 19 files read fully, 17 skimmed, 1 not read. Sampled review. Only the 19 files in files_read_fully were read end to end; the 17 skimmed files were read only around the search hits (the cited line ranges). Everything else was covered by pattern searches over all tracked .py files of the three folders: constant assertions (or True, assert True), skip and xfail markers, sleep and clock use, home directory use, except-then-pass, duplicate test names in one module (none found), tests with no assertion word (about 80 candidates, all sampled ones assert through a helper such as refused()), a patched function called in the same test, fixed /tmp paths and tempfile use, chdir, network calls, real git remote use, and token-shaped strings. Checked and not reported: the four xfail marks all carry a reason and strict=True; os.chdir at tests/skills/test_implement_retry_revert.py line 1121 is undone by the repo fixture's monkeypatch.chdir; tests/skills/test_allowed_files_eval.py line 942 expands the home directory only after HOME is pointed at tmp_path. Token-shaped strings (locations only, values not copied): tests/pr_submit/test_run_log.py lines 95, 97 and 798 and tests/skills/test_clickup_claim.py line 32 hold long token-shaped test values for redaction tests; their lengths do not match a real GitHub token and they look made up, but I did not verify them against any service. Not verified: whether the same tautology and weak or-assertion shapes exist in test_backtest_e2.py, e4.py and e5.py beyond the search hits at e2 line 98 and e5 lines 75 and 78; behaviour of any test at run time (no test was executed); the wording of fixtures; subtle logic errors inside the large test modules (test_worker_contract.py, test_closeout_protocol.py, test_workflow_remediation.py and similar), which were only searched. The merged state used in the test_implement_unattended.py finding was read from the local origin/integration and origin/master refs without fetching.
- **tests-3**: 31 files read fully, 24 skimmed, 3 not read. No test was run; every finding comes from reading the cited lines. Searches run over the whole scope: skip, xfail and skipif marks and pytest.skip calls; constant or always-true assertions; except-then-pass blocks; sleep and elapsed-time checks; clock reads; the real home folder and absolute paths; /tmp and chdir; gh, git remote and network calls; token-shaped strings; module-level mutable state; duplicated test, class and method names in one module (none found); test functions with no assertion-like word (about 80 hits, most were helper calls that assert inside; only the ones I read are reported). Markers: every marker used in scope is registered. stand_in is registered in tests/asks/conftest.py and real_framework in tests/vcs/conftest.py, not in pyproject.toml, which works with --strict-markers; alpha and beta appear only inside sample test text in tests/ci_support/test_record.py. Token-shaped strings: twelve matches, all ordinary words containing 'sk-' (for example inside 'task-'); no real-looking credential found. Not checked: mocks that replace the function under test (the search needed a regex feature the tool lacks), and whether the lane-table warning is filtered somewhere in CI. The four largest files (tests/unit/test_ccsession_tag.py, tests/unit/test_ccsession_tiers.py, tests/hooks/test_launch_level_guard.py, tests/issue_watch/test_cycle.py) were only searched.

## Audit

- Auggie chunks: 0 (the program is not installed; succeeded: 0, retried: 0, skipped: all)
- Reviewer agent chunks: 3 (unreadable results: 0)
- Findings dropped during grounding: 0 (see `audit.log`)
- Persona cross-check: disabled (no Auggie findings to compare with)
- Reviewer agent model: fable (passed as the Agent tool model argument on every spawn)
- Token cost: not measured
