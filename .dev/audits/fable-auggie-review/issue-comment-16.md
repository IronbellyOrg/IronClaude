**Manual code review of the whole code base in the format of /sc:auggie-review, session 1: comment 16 of 17. The auggie pass did not run.**

### tests L27. Test named for session close and resume neither closes a session nor resumes one
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/pr_submit/test_monitor_arm.py:46` (tests)
- Evidence:
```python
def test_t230_session_close_midpoll_is_resumable():
```
- Why: The body runs the skill once, asserts the state is S2_CLASSIFY, and asserts that the argument parser accepts --resume with a path ending in .jsonl. No interruption is simulated and nothing is rebuilt from a run log, so a broken resume path would not fail this test. The docstring admits this; the test id in reports still reads as coverage of T-230.
- Fix: Rename it to say it checks the mid-poll state and the --resume flag, and point T-230 at the crash recovery tests that do the rebuild.
- Orchestrator check: tests/pr_submit/test_monitor_arm.py:46-60 runs run_skill once, asserts the state is S2_CLASSIFY, and asserts parse_args accepts --resume with a .jsonl path; no interruption or rebuild from a run log happens. The docstring at lines 49-53 states this limit openly, so this is a naming issue only.

### tests L28. Shared fake process records its call index after releasing the lock, so concurrent starts can record the wrong index
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/review/decide/eval/fixtures/runner_fakes.py:148` (concurrency)
- Evidence:
```python
self.index = len(fakes.calls) - 1
```
- Why: The call is appended and the start event recorded under fakes.lock (lines 140-147), but self.index is read from len(fakes.calls) after the lock is released. When two fake processes start at the same time on different threads, the second append can land before the first thread reads the length, so both record the same index and one end event is filed under the wrong call. tests/review/decide/eval/test_runner.py lines 515-517 look up (end, index) pairs to prove ordering, and would then raise ValueError or compare the wrong event, giving an intermittent failure unrelated to the product.
- Fix: Set self.index inside the with fakes.lock block, next to the events.append call.
- Orchestrator check: tests/review/decide/eval/fixtures/runner_fakes.py:140-147 appends under fakes.lock but line 148 reads len(fakes.calls) - 1 after the lock is released; start() runs from thread pools (src/superclaude/cli/review/decide/eval/runner.py:796), so two starts can record the same index and tests/review/decide/eval/test_runner.py:515-517 would then raise or compare the wrong event. Test-only fake with a narrow window, so low.

### tests L29. Test named process.py is unchanged only looks at uncommitted edits, so it cannot fail in CI and fails for a developer with work in progress
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/review/decide/eval/test_runner.py:1355` (tests)
- Evidence:
```python
["git", "diff", "--stat", "--", "src/superclaude/cli/pipeline/process.py"],
```
- Why: git diff with no revision compares the working tree with the index. In CI the checkout is clean, so the output is always empty and the test passes even if a commit rewrote process.py; the section comment at line 1347 says the file is reused, never edited, which this does not check. On a developer machine any unstaged edit to that file fails this unrelated eval test.
- Fix: Pin a sha256 of the file (as other tests in this folder do for data files) or diff against a named base commit, or delete the test.
- Orchestrator check: tests/review/decide/eval/test_runner.py:1354-1358 runs git diff --stat with no revision, which compares the working tree with the index only. On a clean checkout it is always empty, and an unstaged local edit to process.py fails it; the heading at line 1347 claims more than is checked.

### tests L30. Seven guard tests for the unattended feature now skip forever because the feature is already merged
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/skills/test_implement_unattended.py:876` (tests)
- Evidence:
```python
pytest.skip("the unattended feature is already in the merge base")
```
- Why: The module-scoped fixture `base` skips when the feature script exists at the merge base of HEAD with origin/integration or origin/master. In this checkout both origin/integration and origin/master hold src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py, so every test that takes `base` (lines 920, 938, 945, 962 and their parameter rows) is skipped on every branch from now on. They add skip noise and their allowed-edit tables (_EDITS, _NO_REMOVAL, _SCANNED) are dead data.
- Fix: Delete the `base` fixture, the tests that use it and the tables only they read; keep the self-tests of the helper functions only if the helpers are still used.
- Orchestrator check: tests/skills/test_implement_unattended.py:873-876 skips when the feature script is in the merge base, and git cat-file shows unattended_report.py present at the merge base with both origin/integration (46dd933c7) and origin/master (cac782927), so the four tests taking `base` (lines 920, 938, 945, 962) skip here. Two overstatements: that is 4 test functions and 15 parameter cases, not seven; and _EDITS is not dead data, because the non-skipped self-tests at lines 969 and 988 read it through _check_edits_not_stale (line 958) and _check_pre_change (line 902). Only _SCANNED and _NO_REMOVAL are read solely by skipped tests. The skip is intended by the comment at lines 874-875.

### tests L31. Lock test asserts a wall-clock window of 1.5 to 4 seconds
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/skills/test_issue_jev_trial.py:283` (tests)
- Evidence:
```python
assert 1.5 < time.monotonic() - start < 4
```
- Why: The test waits for a real lock timeout of about two seconds and fails if the call takes four seconds or more. On a loaded machine or a parallel test run the upper bound can be exceeded with correct code, and the test always costs two real seconds.
- Fix: Inject the wait limit or the clock so the test can use a short limit and assert only the outcome and a lower bound.
- Orchestrator check: tests/skills/test_issue_jev_trial.py:276-283 holds the lock and asserts `1.5 < elapsed < 4`; the product waits LOCK_SECONDS = 2 (src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:64, loop at lines 307-316 with 0.02 s sleeps), so the test always costs about two real seconds and has a two-second margin. That the upper bound is actually exceeded on a loaded machine is plausible but not shown by anything in the repository.

### tests L32. The soft timing check meant to survive a loaded CI host can never fire because a stricter check runs first
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/swarm/test_imm3_parallel.py:143` (tests)
- Evidence:
```python
assert elapsed < _SOFT_BUDGET_SEC
```
- Why: The comment at lines 68-71 says the 1.0 second soft budget exists for a heavily loaded CI host where the 0.4 ratio might flake. The hard assertion elapsed < 0.64 at line 135 runs before it, so on such a host the test already failed; whenever line 143 is reached it is true. The test stays dependent on wall-clock time with only 0.24 seconds of slack over four 0.4 second sleeps, and the overlap test at line 146 already proves parallelism without a clock budget.
- Fix: Keep the interval-overlap test as the proof of parallelism and make the wall-clock test assert only elapsed < sequential time (1.6 seconds), or drop the dead soft assertion.
- Orchestrator check: tests/swarm/test_imm3_parallel.py:135 asserts elapsed < 0.64 (line 66: 4 * 0.4 * 0.4) before line 143 asserts elapsed < 1.0, so line 143 can never be the one that fails, which contradicts the comment at 68-71. The slack is 0.24 seconds over one 0.4 second parallel sleep.

### tests L33. Test named for write_manifest never calls it, duplicates an earlier test, and creates a fixed-name folder outside tmp_path
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/swarm/test_output_confinement.py:243` (tests)
- Evidence:
```python
def test_write_manifest_rejects_symlinked_output_dir_escape(
```
- Why: The body calls only confine_path on a symlink that points outside the root (line 266), which is the same case test_confine_path_rejects_symlink_escape covers at lines 97-110; write_manifest is not exercised, so a manifest writer that skipped confinement would still pass. The docstring says it hands in a missing output_dir, but the folder is created at line 257. Both tests create a fixed-name folder in tmp_path.parent (lines 103 and 256), a directory shared by every test of the session.
- Fix: Call the manifest writer with the symlinked folder and expect OutputConfinementError, and create the outside target with tmp_path_factory.mktemp.
- Orchestrator check: tests/swarm/test_output_confinement.py:243-271 never calls write_manifest; its only check is confine_path on a symlink at line 266, the same case as lines 97-110. The docstring speaks of a missing output_dir while line 257 creates the target, and lines 103 and 256 create fixed-name folders in tmp_path.parent.

### tests L34. Merge lazy-import test still turns an ImportError into a skip although the merge module has shipped
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/swarm/test_reduce.py:495` (tests)
- Evidence:
```python
pytest.skip("merge module not yet implemented (T05.02)")
```
- Why: src/superclaude/cli/swarm/merge.py exists, so the pre-T05.02 state the skip describes is over. If the default lazy import in reduce_wave3 breaks (renamed function, circular import), this test reports a skip instead of a failure, hiding the regression it was written to pin.
- Fix: Remove the try/except and let the ImportError fail the test.
- Orchestrator check: tests/swarm/test_reduce.py:486-495 turns ImportError from the default merge path into a skip. src/superclaude/cli/swarm/merge.py exists and defines mechanical_merge at line 50, and reduce.py:323 imports it lazily, so a broken import would now show as a skip.

### tests L35. Atomic-write source guard reads state.py through a path relative to the current directory
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/swarm/test_state.py:40` (tests)
- Evidence:
```python
state_module_src = Path("src/superclaude/cli/swarm/state.py").read_text(
```
- Why: The test passes only when pytest is started from the repository root; from any other directory it fails with FileNotFoundError, which reads as a product failure. The same file already imports the module (line 26), so the path can be taken from the module itself.
- Fix: Read Path(superclaude.cli.swarm.state.__file__) or anchor on Path(__file__).
- Orchestrator check: tests/swarm/test_state.py:40-42 reads Path("src/superclaude/cli/swarm/state.py") relative to the current directory with no existence check, so it raises FileNotFoundError outside the repository root. Line 26 already imports the module, as the finding says.

### tests L36. Test has no assertion and cannot fail
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/swarm/test_uv_enforcement.py:68` (tests)
- Evidence:
```python
_ = SWARM_DIR.exists()
```
- Why: test_swarm_dir_scan_runs_even_when_empty only evaluates a boolean and discards it. Its docstring says the guard must be exercised so it cannot silently no-op, but the scan function is not called here. Relatedly _iter_swarm_sources (lines 45-46) returns an empty list when the folder is missing, so the real scan test at line 72 would pass with nothing scanned if the package moved.
- Fix: Replace the body with assert SWARM_DIR.is_dir() and assert _iter_swarm_sources(), now that the package exists.
- Orchestrator check: tests/swarm/test_uv_enforcement.py:59-68 has a body of one line, _ = SWARM_DIR.exists(), with no assertion and no call to the scan. Lines 45-46 return an empty list when the folder is missing, so the scan test at line 72 would pass with nothing scanned.

### tests L37. Shared Orca fake skips its argument check if the checker is renamed
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/sweep/conftest.py:157` (tests)
- Evidence:
```python
check = getattr(probes, "check_orca_argv", None)
```
- Why: The fake that every sweep test uses looks up the real argument checker by name and runs it only if found; the comment says the checker was to be added by a later item. The checker exists now (src/superclaude/cli/sweep/probes.py:351). If it is renamed or removed, the fake quietly stops checking arguments and every sweep test keeps passing. Line 164 has the same fallback for the result class.
- Fix: Call probes.check_orca_argv and probes.OrcaResult directly so a rename fails at once.
- Orchestrator check: tests/sweep/conftest.py:157-159 looks up check_orca_argv with getattr and skips the check when it is missing, and line 164 does the same for OrcaResult; both exist now (src/superclaude/cli/sweep/probes.py:351 and 193). 'Every sweep test keeps passing' is overstated: a rename would fail the tests that call probes.check_orca_argv directly (tests/sweep/test_probes_allowlist.py:461, 467, 534, tests/sweep/test_cli_contract.py:1313, tests/sweep/test_readonly.py:570), so only the fake's own argument checking would stop silently.

### tests L38. The probe sequence in the threshold bracket model is computed and never read
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/troubleshoot/_procedures.py:369` (dead-code)
- Evidence:
```python
seq = [n, n - 2, n - 4, n - 6]
```
- Why: `seq` is built, extended at line 371 when no probe passed, and then never used: the rest of the function works on every key of `results`. The second argument `n` therefore has no effect on the returned bracket, so the rule the list stands for (which sizes are probed, and the extension to n-12) is not modelled and not tested by tests/troubleshoot/test_threshold_bracket.py.
- Fix: Either restrict the result to the keys in `seq` and test the extension, or delete `seq` and the `n` parameter.
- Orchestrator check: tests/troubleshoot/_procedures.py:369-371 builds and extends `seq`, and lines 372-389 never read it; every later expression iterates over `results`, so the parameter `n` cannot change the returned value. tests/troubleshoot/test_threshold_bracket.py:33 passes n but none of its three cases can detect this.

### tests L39. The test copy of the cosmetic-loop counter never resets on a Bash call and does not exempt job-*.md, against the skill text
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `tests/troubleshoot/_procedures.py:403` (tests)
- Evidence:
```python
if tool in {"ls", "Write"} or tool.startswith("Bash"):
```
- Why: Every call whose tool starts with Bash is skipped here, so the later branch at line 411 (tool in {"Read", "Bash"} and path outside the output folder resets the count) can never see a Bash call. The skill says the counter resets on a source or artifact Read or a Bash inspection, and lists job-*.md among the exempt reads (src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md line 544); the exempt pattern at line 396 has job-*.log but not job-*.md. The one test (tests/troubleshoot/test_cosmetic_counter.py) uses a log with no Bash line and no job-*.md line, so it passes while the model disagrees with the rule it is the acceptance test for.
- Fix: Let a Bash call on a path outside the output folder reset the count, add job-*.md to the exempt pattern, and add one Bash line and one job-*.md line to fixtures/counters/cosmetic-log.txt.
- Orchestrator check: tests/troubleshoot/_procedures.py:403 skips every call whose tool starts with Bash, so the Bash half of the reset branch at line 411 is unreachable, and the exempt pattern at line 396 has job-*.log but no job-*.md, while SKILL.md:544 lists job-*.md as exempt and says a Bash inspection resets the counter; fixtures/counters/cosmetic-log.txt (19 lines) has no Bash line and no job-*.md line. Lowered to low because the faulty code is a test-only model, not shipped code, and is not on a critical path.

### tests L40. Skip guards and docstrings still describe the troubleshoot hardening references as not landed, and claim the repository has no xfail
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/troubleshoot/backtest/_impl_guard.py:6` (docs)
- Evidence:
```python
``importorskip`` (nothing to import) and never ``xfail`` (zero occurrences in this repo; SKIP is the
```
- Why: All five references the guards test for exist under src/superclaude/skills/sc-troubleshoot-protocol/refs/, so every requires_impl_ref skip condition is now permanently false and points at finished work. The text is stale in three places: this docstring says xfail has zero occurrences (it is used in tests/skills/test_implement_commit_rules.py lines 284 and 391, tests/skills/test_workflow_remediation.py line 4121 and tests/pr_submit/test_planted_instruction.py line 130); test_catch_rate_aggregation.py line 9 says today's state is not_run and line 49 says complete is unreachable, while the live path now yields complete.
- Fix: Remove the skip guards (or keep one existence assertion), delete the not_run branch comments, and correct the three stale statements.
- Orchestrator check: All reference files the guards test for exist under src/superclaude/skills/sc-troubleshoot-protocol/refs/ (runtime-entrypoint-verification, unmask-and-sweep, contract-enumeration, effective-input-proof, plus the two foundation files), so the skip conditions in tests/troubleshoot/backtest/_impl_guard.py:30-57 are false. The docstring at _impl_guard.py:6 says xfail has zero occurrences, but pytest.mark.xfail is at tests/skills/test_implement_commit_rules.py:284 and :391, tests/skills/test_workflow_remediation.py:4121 and tests/pr_submit/test_planted_instruction.py:130; test_catch_rate_aggregation.py:9, :49 and :130 still describe the not-landed state. Small correction: the five escapes map to four distinct reference files, not five.

### tests L41. Five shared fixtures and markers are defined and never used
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/troubleshoot/backtest/conftest.py:21` (dead-code)
- Evidence:
```python
def replay_scratch_root() -> Iterator[Path]:
```
- Why: A search of all of tests/ finds no user of replay_scratch_root or catch_rate_output_dir (both of this file), of tmp_skill_dir or mock_monitor in tests/pr_submit/conftest.py (test_monitor_arm.py defines its own recorder and names mock_monitor only in a docstring), or of requires_hardening_impl in _impl_guard.py. The pr_submit conftest docstring (lines 3-6) advertises mock_monitor and tmp_skill_dir as provided fixtures; tmp_skill_dir also takes a monkeypatch argument it does not use.
- Fix: Delete the five unused names and the docstring lines that advertise them.
- Orchestrator check: A search of all of tests/ for replay_scratch_root, catch_rate_output_dir, tmp_skill_dir, mock_monitor and requires_hardening_impl finds only their definitions (tests/troubleshoot/backtest/conftest.py:21 and :41, tests/pr_submit/conftest.py:63 and :85, _impl_guard.py:32), the conftest docstring at lines 5-6, and a docstring mention at test_monitor_arm.py:17. tmp_skill_dir takes monkeypatch at line 85 and never uses it.

### tests L42. Backtest teardown runs git worktree prune on the real shared repository
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/troubleshoot/backtest/git_replay.py:235` (tests)
- Evidence:
```python
["git", "worktree", "prune"],
```
- Why: The replay tests add a real worktree to the repository the tests run from and, on teardown, run `git worktree prune` there. Prune removes the record of every worktree whose folder is missing at that moment, not only the test's own, so a run can drop another session's record when its folder is temporarily absent (an unmounted or mid-move checkout). The tests also depend on five pinned commits being present in the real history and skip otherwise. The comment at lines 206-208 promises that only the test's own worktree is touched, which holds for unlock and remove but not for prune.
- Fix: Drop the prune call (remove --force already deletes the record of the test's own worktree) or replay in a throwaway clone under tmp_path.
- Orchestrator check: tests/troubleshoot/backtest/git_replay.py:233-241 runs `git worktree prune` with cwd set to the real repository root (_repo_anchor, lines 120-142, uses git rev-parse --show-toplevel), and prune is repository-wide, not limited to the test's own worktree. Two limits on the claim: harm needs another worktree's folder to be missing at that moment, which is a runtime state nothing in the repository shows; and the comment at lines 206-208 speaks only of the unlock step, so it does not make a promise about prune (the docstring at lines 165-167 says openly that prune always runs).

### tests L43. Backtest tests end by asserting fields of an object they built on the line above
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/troubleshoot/backtest/test_backtest_e1.py:75` (tests)
- Evidence:
```python
assert result.verdict == VERDICT_MISS and result.negative_witness is True
```
- Why: `result` is built at lines 67-74 with verdict=VERDICT_MISS and negative_witness=True, so this assertion only reads back two constructor arguments and cannot fail. The same closing lines are in tests/troubleshoot/backtest/test_backtest_e3.py lines 92-100. A reader takes it for a verdict check; the real check is the two assertions above it.
- Fix: Delete the constructed result and its assertion in both files.
- Orchestrator check: tests/troubleshoot/backtest/test_backtest_e1.py:67-75 builds EscapeResult(verdict=VERDICT_MISS, negative_witness=True) and then asserts those two fields; test_backtest_e3.py:92-100 does the same. Both assertions only read back constructor arguments; the real checks are the assertions above them (e1 lines 62-65, e3 lines 85-91).

### tests L44. The 'new gate catches' backtest checks pass on almost any text, for example any file containing the word runtime
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/troubleshoot/backtest/test_backtest_e1.py:88` (tests)
- Evidence:
```python
assert "--file" in text or "runtime" in low or "entrypoint" in low, (
```
- Why: The file under test is runtime-entrypoint-verification.md, and the check passes if it contains `runtime` or `entrypoint` anywhere, so the claimed catch mechanism (a local path handed to the cloud-only --file flag) could be deleted from the reference and the test would still pass. test_backtest_e3.py line 111 has the same shape (`warn` or `advisory` or `continue`). These tests are the only evidence behind the reported catch rate.
- Fix: Assert the specific sentence or marker that states the catch rule, with `and` between required parts, or name the test as a presence check only.
- Orchestrator check: tests/troubleshoot/backtest/test_backtest_e1.py:88 passes on `runtime` or `entrypoint` anywhere in a file named runtime-entrypoint-verification.md, and test_backtest_e3.py:108 and :111 accept `swept` and any of warn/advisory/continue. One overstatement: these tests are not the evidence behind the catch rate; the rate is derived from whether the reference file exists (test_catch_rate_aggregation.py:61-64), and line 85 of e1 does require the specific phrase `negative witness`.

### tests L45. Catch-rate collection test compares a value with the same expression that produced it
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/troubleshoot/backtest/test_catch_rate_aggregation.py:107` (tests)
- Evidence:
```python
assert rec.verdict == (VERDICT_CATCH if ref_present else VERDICT_MISS)
```
- Why: `rec` comes from _collect_escape_results in the same file (lines 61-90), which sets the verdict to CATCH exactly when the reference file exists; the test then recomputes that same file-exists check and compares. The two sides are always equal, so the five parameter rows cannot fail. The second assertion (wave) likewise compares a field copied from the same tuple.
- Fix: Remove the test, or assert something not derived from the same expression (for example that all five references exist now that they have landed, so the status is `complete`).
- Orchestrator check: tests/troubleshoot/backtest/test_catch_rate_aggregation.py:61-90 sets verdict to CATCH exactly when (HARDENING_REFS / _ESCAPE_REFS[id]).exists(), and lines 106-107 recompute the same exists() call and compare, so the assertion cannot fail; line 108 compares wave with the value copied from the same escape object at lines 73 and 84.

### tests L46. Reflexion tests with no assertion, and one that asserts True
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/unit/test_reflexion.py:35` (tests)
- Evidence:
```python
reflexion.record_error(error_info)
```
- Why: test_record_error_basic (line 23), test_record_error_with_solution (line 37) and test_reflexion_memory_persistence (line 98) call record_error and assert nothing, so they only prove that no exception is raised. The persistence test never reads the memory folder it is named after. test_reflexion_with_real_exception ends with `assert True` at line 183.
- Fix: After record_error, read solutions_learned.jsonl in the redirected folder and assert the recorded entry is there.
- Orchestrator check: tests/unit/test_reflexion.py:23-35, 37-48 and 98-109 call record_error and assert nothing, the persistence test never reads the folder it was given, and line 183 is `assert True`. record_error writes solutions_learned.jsonl (src/superclaude/pm_agent/reflexion.py:131-132), so a real check was available.

### tests L47. Pollution fingerprint test depends on the local date and on test order
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/unit/test_reflexion_pollution_guard.py:50` (tests)
- Evidence:
```python
today = datetime.now().strftime("%Y-%m-%d")
```
- Why: The test fails when docs/mistakes holds a file named for today's local date. It runs at whatever point the scheduler gives it, so it sees only files written by tests that ran before it in the same process, and a run that crosses midnight looks for the wrong date. A real mistake file a developer adds today with the name pattern test_*-<date>.md also fails it. The session snapshot in tests/conftest.py:121 already covers the same risk without these limits.
- Fix: Delete this test and rely on the session snapshot fixture.
- Orchestrator check: tests/unit/test_reflexion_pollution_guard.py:50-52 builds today's local date and fails on any docs/mistakes file matching test_*-<date>.md or unknown-<date>.md, and it only sees what earlier tests in the same process wrote; the session check at tests/conftest.py:121-172 covers the same risk. The risk is narrower than stated: lines 47-48 skip the test when docs/mistakes does not exist, and that folder is absent and untracked in this checkout.

### tests L48. Usage tracking test asserts only if the attribute exists
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/unit/test_token_budget.py:55` (tests)
- Evidence:
```python
if hasattr(manager, "used"):
```
- Why: Both assertions of test_token_usage_tracking are guarded by hasattr checks on `used` and `remaining`. If the class lacks them, or loses them later, the test runs no assertion and passes.
- Fix: Assert the attributes unconditionally, or delete the test if the class has no usage tracking.
- Orchestrator check: tests/unit/test_token_budget.py:55-59 guards both assertions with hasattr. Today both attributes exist (src/superclaude/pm_agent/token_budget.py:46 and 71-74), so the assertions do run now; the weakness is only that a later loss of either attribute would pass silently.

### tests N1. Helper docstring says it runs python -m superclaude while the code runs the console script
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `tests/cli/eval/test_exit_codes.py:138` (docs)
- Evidence:
```python
Uses ``sys.executable -m superclaude`` to avoid depending on the
```
- Why: Line 145 builds the command from SUPERCLAUDE_BIN, the installed console script, and the docstring at lines 64-65 of the same file says python -m superclaude fails because the package has no __main__. The two docstrings in one file contradict each other.
- Fix: Reword the _run_eval docstring to say it runs the console script.
- Orchestrator check: tests/cli/eval/test_exit_codes.py:138-139 says the helper uses sys.executable -m superclaude, line 145 builds the command from SUPERCLAUDE_BIN, and lines 64-65 say python -m superclaude fails. The docstring is wrong.

### tests N2. Second half of the assertion can never matter
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `tests/sweep/test_probes_allowlist.py:1575` (style)
- Evidence:
```python
assert elapsed == 90.0 and elapsed < 120
```
- Why: Once elapsed equals 90.0 it is below 120, so the second comparison adds nothing. The test name speaks of finishing under 120 s while the real check is exactly 90 s.
- Fix: Keep `assert elapsed == 90.0` and say 90 s in the name, or keep only the bound.
- Orchestrator check: tests/sweep/test_probes_allowlist.py:1575 is `assert elapsed == 90.0 and elapsed < 120`; the second comparison is implied by the first, and the test name at line 1560 speaks of 120 s while the real check is exactly 90 s.

### tests: cross-cutting observations (not tied to one line; NOT re-checked by a second agent)
- **Guards that wait for task T04.10 are dead: every name they wait for already exists** (dead-code, reviewer grade low): _new_run_id, _run_one_spec, _compute_run_stats and the three RUN_*_EXIT_CODE constants are all defined in src/superclaude/cli/eval/commands.py (lines 576-583, 1324, 1414, 1487). The helper functions that skip when they are missing, and the docstrings that say Skipped until T04.10 wires the run-loop closure, describe a state that ended. They add about 150 lines of skip plumbing and make it hard to see which skips are real (the three permanent ones reported above). Fix: Delete the T04.10 probes and their docstring paragraphs; keep only skips whose condition can still be true. Files: `tests/cli/eval/test_exit_codes.py`, `tests/cli/eval/test_retention_policy.py`, `tests/cli/eval/test_no_mcp_skip.py`, `tests/cli/eval/test_no_pty_exclusion.py`, `tests/cli/eval/test_single_command.py`
- **Several tests check the checkout's own recorded data or git state and skip when it is absent** (tests, reviewer grade low): These read .dev/reflect run folders, .dev requirement files, a git tag or a snapshot folder from the working checkout and skip when it is missing. They are honest about the reason, but their result depends on what happens to be on disk (a shallow clone, a trimmed archive, a new recorded run), not on the code, and a skip in CI would go unnoticed. Fix: Have CI fail when any of these named tests is skipped, or copy the small inputs they need into tests fixtures. Files: `tests/review/test_review_manifest.py`, `tests/cli/reflect/test_shadow_exit_script.py`, `tests/cli/reflect/test_verdict_replay_script.py`, `tests/review/decide/eval/test_report.py`, `tests/cli/test_install_retired_files.py`, `tests/cli/test_estimate_registered.py`, `tests/review/test_reflect_cluster_pairs.py`
- **Credential-shaped strings in a scanner test (location only, values not copied)** (security, reviewer grade nit): Lines 16, 43, 66, 71, 88, 91 and 106 hold strings shaped like API keys or tokens. They are inputs for the credential scanner under test and were not verified as live or dead; no other file in the four folders matched the common key patterns that were searched (sk-, ghp_, github_pat_, AKIA, private key headers, tvly-, xox, JWT). Fix: Confirm the strings are invented and, if a secret scanner runs on the repository, allowlist this file by path. Files: `tests/audit/test_credential_scanner.py`
- **Wall-clock sleeps and timing budgets across the eval and swarm tests** (tests, reviewer grade low): Grep found about 40 time.sleep calls in test modules, some used as the proof itself (for example a 0.4 second wait to show a detached child did not write, or a 0.6 second wait to show a log stopped growing). Only test_imm3_parallel.py was read closely enough to report; the others were seen only as grep hits or partial reads and may be sound. Fix: Review each sleep-as-proof site and replace it with an event or a polled condition with a generous timeout. Files: `tests/swarm/test_imm3_parallel.py`, `tests/cli/eval/test_orchestrator.py`, `tests/cli/eval/test_disk_budget.py`, `tests/cli/eval/test_signal_handling.py`, `tests/review/decide/eval/test_proxy.py`, `tests/cli/test_codegraph_session_start_hook.py`
- **Most of tests/troubleshoot checks Python models that live in the tests folder, not shipped code** (tests, reviewer grade medium): The troubleshoot skill is Markdown. _procedures.py and _assertions.py re-implement its rules in Python by hand, and the tests assert on those re-implementations and on fixtures written for them. A change to the skill text does not fail these tests, and the models have already drifted from the text (the cosmetic counter finding). The backtest catch rate is likewise derived from whether a reference file exists. Fix: Say in the module docstrings that these are models, and add text checks that tie each modelled rule to the sentence of the skill it copies, so a change on either side fails. Files: `tests/troubleshoot/_procedures.py`, `tests/troubleshoot/_assertions.py`, `tests/troubleshoot/test_cosmetic_counter.py`, `tests/troubleshoot/test_threshold_bracket.py`, `tests/troubleshoot/backtest/test_catch_rate_aggregation.py`
- **Several tests create files outside pytest's tmp_path** (tests, reviewer grade low): The E1 and E3 replay snippets call tempfile.mkdtemp in a child process and never remove the folder (test_backtest_e1.py line 42, test_backtest_e3.py line 48), so each run leaves a folder in the system temp directory. git_replay.checkout_worktree defaults to mkdtemp (line 184), test_release_testing_live_session.py uses /tmp/rt-live-test-<random> (line 100) and removes it by a glob in teardown, and two modules keep a per-process seed repository from mkdtemp removed at exit (test_issue_orca_worktree.py line 224, test_release_protocol.py line 322). Fix: Pass tmp_path (or a tmp_path_factory folder) into these helpers; in the replay snippets use a TemporaryDirectory block. Files: `tests/troubleshoot/backtest/test_backtest_e1.py`, `tests/troubleshoot/backtest/test_backtest_e3.py`, `tests/troubleshoot/backtest/git_replay.py`, `tests/skills/test_release_testing_live_session.py`, `tests/skills/test_issue_orca_worktree.py`, `tests/skills/test_release_protocol.py`
- **The oldest test files (pm_agent and early pipeline) hold most of the tests that cannot fail** (tests, reviewer grade low): Searches for `or True`, `assert True`, length-at-least-zero, hasattr guards and assertions under an if found hits almost only in these files. The newer folders (asks, sweep, issue_watch, hooks, vcs, observe) came up clean on the same searches. Fix: Give these six files one cleanup pass instead of fixing single lines. Files: `tests/unit/test_reflexion.py`, `tests/unit/test_token_budget.py`, `tests/integration/test_pytest_plugin.py`, `tests/pipeline/test_dataflow_pass.py`, `tests/pipeline/test_release_gate_validation.py`, `tests/pipeline/test_trailing_gate.py`
- **Skip conditions and fallbacks written for work that is now finished** (tests, reviewer grade low): tests/vcs/conftest.py:505-506 skips when the helper scripts folder 'does not exist yet' (it exists), tests/sweep/test_cli_contract.py:494-497 skips when a tracked fixture is missing, and the push-hook and sweep cases are listed as findings. Each one turns a later loss of that file or line into skipped tests instead of a failure. Fix: Turn each of these guards into an assertion. Files: `tests/hooks/test_launch_level_pre_push.py`, `tests/vcs/conftest.py`, `tests/sweep/test_cli_contract.py`, `tests/sweep/conftest.py`
- **Short wall-clock limits in tests that run four processes at a time** (tests, reviewer grade low): Besides the 50 ms limit reported above, tests/engine/test_schedule.py:192 allows 0.5 s, tests/engine/test_cli.py:119 allows 1.0 s and tests/asks/test_module_relay.py:520 allows 5 s for work on 2,000 real file appends. These measure real time and can fail on a loaded runner. I did not observe a failure; this is a risk note. Fix: Where the point is 'does not wait', assert on a fake clock or on the call that would block instead of on elapsed time. Files: `tests/pipeline/test_gate_performance.py`, `tests/engine/test_schedule.py`, `tests/engine/test_cli.py`, `tests/asks/test_module_relay.py`

## Area: plugins, docs, root agents/commands/skills and root documents

Report: `.dev/audits/fable-auggie-review/plugins-docs/REVIEW.md`. 24 findings.

### plugins-docs M1. Security policy sends vulnerability reports and questions to the upstream project
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `SECURITY.md:711` (docs)
- Evidence:
```markdown
- **Security Advisories**: <[the public parent repository]/security/advisories>
```
- Why: The repository CLAUDE.md forbids any issue, comment or other interaction on the upstream repository, and this fork is private. SECURITY.md names the upstream advisories page (line 711), the upstream discussions page (line 733) and, at lines 16 and 20, the personal mailbox of an upstream author as the only reporting contacts. A reader who follows the policy discloses a weakness in private fork code to people outside the fork, and the fork's own maintainers never hear of it.
- Fix: Replace the contacts with the fork's own private reporting channel (for example private vulnerability reporting on IronbellyOrg/IronClaude) and remove the upstream links.
- Orchestrator check: SECURITY.md:711 and :733 link to the upstream project's advisories and discussions pages, and lines 16 and 20 give one address on a consumer mail domain (not an IronbellyOrg one) as the only reporting contact; CLAUDE.md:41-43 forbids any interaction with the upstream project and calls this the private fork. Not established from the repository: that the mailbox belongs to an upstream author.

### plugins-docs L1. CLAUDE.md says make install includes ruff, but it does not install ruff
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `CLAUDE.md:109` (docs)
- Evidence:
```markdown
make install       # editable install with dev dependencies (ruff included)
```
- Why: make install runs 'uv pip install -e ".[dev]"' (Makefile line 8) and the dev extras in pyproject.toml lines 46-51 are pytest-cov, pytest-benchmark, scipy and mypy. Ruff is run through scripts/ruff.sh, which downloads the pinned version with uvx at call time. CONTRIBUTING.md line 52 already says a bare 'ruff' or 'uv run ruff' is not a supported gate, so the comment misleads a reader into expecting ruff in the environment.
- Fix: Drop '(ruff included)' or replace it with 'ruff runs through scripts/ruff.sh'.
- Orchestrator check: CLAUDE.md:109 says 'ruff included', Makefile:8 runs 'uv pip install -e ".[dev]"', and the dev extras at pyproject.toml:45-50 are pytest-cov, pytest-benchmark, scipy and mypy with no ruff; ruff runs through scripts/ruff.sh from the version in .ruff-version (CONTRIBUTING.md:52).

### plugins-docs L2. A blocked task file from June sits at the repository root, assigned to a removed agent
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `POST-REFLECT-TASK.md:11` (dead-code)
- Evidence:
```markdown
assigned_to: "rf-task-executor"
```
- Why: The file is a 650-line task list with status Blocked (line 6), 90 checked and 20 unchecked items, last changed on 2026-06-25. Its assignee, the agent rf-task-executor, was removed (docs/developer-guide/agent-dispositions.md), and the task folder it reads from under .dev/tasks/to-do/ no longer exists. Task files belong under .dev/tasks/ by the repository rules; the only thing that names this root file is one test fixture string.
- Fix: Move the file to .dev/tasks/archive/ (updating tests/review/test_review_card_convert.py line 338 if the path matters there) or delete it.
- Orchestrator check: POST-REFLECT-TASK.md is 650 lines, line 6 is status Blocked, line 11 is assigned_to rf-task-executor, it has 90 checked and 20 unchecked items and its last commit is dated 2026-06-25; src/superclaude/agents/rf-task-executor.md does not exist (agent-dispositions.md:63 marks it removed), the .dev/tasks/to-do/TASK-RF-reflect-reviewer-guard-20260622-200400 folder is absent, and the only other mention is the fixture string at tests/review/test_review_card_convert.py:338-339.

### plugins-docs L3. Project index is a 4.3.5 snapshot that contradicts itself and the code
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `PROJECT_INDEX.md:36` (docs)
- Evidence:
```markdown
- Groups: `eval`, `swarm`, `recommend`, `init-lite`, `reflect`
```
- Why: src/superclaude/cli/main.py registers 16 groups; the index lists five. The index says the package is version 4.3.5 (it is 6.5.0), gives '36 skill packages' at line 16 and 'Skills (26)' at line 73, names a cli/prd/ subpackage that does not exist, and lists uv.lock, which is not tracked. PROJECT_INDEX.json carries the same numbers. README.md line 225 warns that the file is old, but the file itself carries no such warning.
- Fix: Regenerate both index files or delete them; if kept, put the 'old snapshot' warning at the top of the files themselves.
- Orchestrator check: PROJECT_INDEX.md:4 says version 4.3.5, line 16 says 36 skill packages and line 73 'Skills (26)', line 36 lists five groups while src/superclaude/cli/main.py:570-631 registers 16, line 67 names a prd subpackage that does not exist under src/superclaude/cli, and line 81 lists uv.lock, which git does not track; PROJECT_INDEX.json:5 also says 4.3.5 and README.md:225 carries the only 'older snapshot' warning.

### plugins-docs L4. README test command points at a folder that does not exist
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `README.md:124` (docs)
- Evidence:
```markdown
uv run pytest tests/pm_agent/ -v
```
- Why: There is no tests/pm_agent folder; the confidence tests live in tests/unit/ (for example tests/unit/test_confidence.py). A new contributor who copies the 'Run tests' block gets a pytest 'file or directory not found' error on the second line.
- Fix: Replace the line with a path that exists, for example 'uv run pytest tests/unit/test_confidence.py -v'.
- Orchestrator check: README.md:124 reads 'uv run pytest tests/pm_agent/ -v', tests/pm_agent does not exist and tests/unit/test_confidence.py does; docs/developer-guide/technical-architecture.md:361 already records that this folder does not exist. Lowered from medium: one wrong path in a test example, with a clear pytest error and the working 'make test' on the line above it.

### plugins-docs L5. Security policy names PyPI and npm as official download sources, the README says PyPI is a different product
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `SECURITY.md:400` (docs)
- Evidence:
```markdown
- Download SuperClaude only from official sources (PyPI, npm, GitHub releases)
```
- Why: README.md line 57 states that the 'superclaude' package on PyPI is the upstream framework and not this project, and that the package must be installed from this repository. A user who follows the security advice installs a different code base while believing it is the safe choice.
- Fix: Change the line to name only the IronbellyOrg/IronClaude repository as the source.
- Orchestrator check: SECURITY.md:400 names PyPI, npm and GitHub releases as official sources, while README.md:57 says the 'superclaude' package on PyPI is the upstream framework and that the package must be installed from this repository.

### plugins-docs L6. Security policy links to documentation paths that do not exist
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `SECURITY.md:773` (docs)
- Evidence:
```markdown
- [Quick Start Practices Guide](docs/Reference/quick-start-practices.md) - Security-focused usage patterns
```
- Why: Nine links use the folder names docs/Reference, docs/Developer-Guide and docs/User-Guide. The real folders are lower case (docs/reference, docs/developer-guide, docs/user-guide), so the links are dead on a case-sensitive file system and on GitHub. quick-start-practices.md does not exist under either spelling.
- Fix: Lower-case the folder names and drop or replace the two links to quick-start-practices.md.
- Orchestrator check: SECURITY.md has nine links (lines 735, 773-776, 780, 781, 787, 794) under docs/Reference, docs/Developer-Guide and docs/User-Guide; the docs folder holds only the lower-case reference, developer-guide and user-guide, and quick-start-practices.md does not exist under docs/reference.

### plugins-docs L7. Security policy describes version 4.1.5 and a command that does not exist
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `SECURITY.md:842` (docs)
- Evidence:
```markdown
**Version**: 4.1.5 (Updated for v4 architectural changes)
```
- Why: The package is at 6.5.0 (pyproject.toml line 7), yet the policy says it was last updated in December 2024 for version 4.1.5 and its supported-versions table at line 178 lists 4.1.x as current. Line 48 tells reporters to run 'SuperClaude --version'; the installed command is the lower-case 'superclaude' (pyproject.toml line 66), so on Linux the documented command is not found.
- Fix: Update the version table and footer to the 6.x line and change the command to 'superclaude --version'.
- Orchestrator check: SECURITY.md:842 reads 'Version: 4.1.5', line 840 says last updated December 2024, line 178 lists 4.1.x as current, and line 48 gives 'SuperClaude --version'; pyproject.toml:7 is 6.5.0 and pyproject.toml:66 defines the command as lower-case 'superclaude'.

### plugins-docs L8. Root agents and commands READMEs tell editors to edit the plugin copy first
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `agents/sc-README.md:16` (docs)
- Evidence:
```markdown
1. Edit files in `plugins/superclaude/agents/`
```
- Why: Both root READMEs say the plugin folder is where edits are made and that src/superclaude is the copy ('Copy changes to src/superclaude/agents/'). The repository CLAUDE.md and src/superclaude/agents/README.md say the opposite: src/superclaude is the source of truth. A contributor who follows the root README edits a file that no installer reads and that a later copy from the source overwrites. The same file lists three agents and promises a change 'in v5.0' while the package is at 6.5.0.
- Fix: Delete the two root READMEs or replace their text with a pointer to src/superclaude/agents/README.md and src/superclaude/commands/README.md.
- Orchestrator check: agents/sc-README.md:13-20 and commands/sc-README.md:13-20 say the files are copies from plugins/superclaude, tell the editor to edit the plugin folder first, list three items and promise a change 'In v5.0'; src/superclaude/agents/README.md:7 and CLAUDE.md say src/superclaude is the source of truth, and pyproject.toml:7 is 6.5.0. Lowered from medium: these are old documentation files in an unused root folder, not documentation of a public interface.

### plugins-docs L9. Three root agent files have no source file any more
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `agents/sc-business-panel-experts.md:2` (dead-code)
- Evidence:
```markdown
name: sc-business-panel-experts
```
- Why: docs/developer-guide/agent-dispositions.md records that business-panel-experts, frontend-architect and learning-guide were removed by issue 1188 together with their plugin copies. The root copies agents/sc-business-panel-experts.md, agents/sc-frontend-architect.md and agents/sc-learning-guide.md were left behind and have no file in src/superclaude/agents/ or plugins/superclaude/agents/.
- Fix: Remove the three root files after checking the two tests that name root agent paths.
- Orchestrator check: agents/sc-business-panel-experts.md, agents/sc-frontend-architect.md and agents/sc-learning-guide.md exist, and no file of those names exists in src/superclaude/agents or plugins/superclaude/agents; docs/developer-guide/agent-dispositions.md:26, 37 and 47 mark all three 'removed' by issue 1188 together with their plugin copies.

### plugins-docs L10. Root commands, agents and skills folders are a stale third copy that a root plugin manifest still exposes
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `commands/sc-recommend.md:2` (architecture)
- Evidence:
```markdown
name: sc:recommend
```
- Why: All 20 root command files, all 18 root agent files that still have a source file, and skills/confidence-check/SKILL.md differ from src/superclaude. The gaps are large: commands/sc-recommend.md has 999 lines against 154 in the source, commands/sc-pm.md 591 against 112, commands/sc-reflect.md 87 against 315. .claude-plugin/plugin.json at the repository root (name 'sc', version 4.3.0) makes the repository root loadable as a plugin, so anyone who adds it gets these old commands. No Makefile target, sync step or drift list covers the root folders; only three tests pin single lines in four of the files.
- Fix: Delete the root agents, commands and skills folders and the root manifest, or add them to the same drift baseline as plugins/superclaude so the state is at least recorded.
- Orchestrator check: Every root command file and every root agent file that has a source twin differs from it (cmp), skills/confidence-check/SKILL.md differs, the line counts 999/154, 591/112 and 87/315 are right, and .claude-plugin/plugin.json is name 'sc', version 4.3.0. Corrections: there are 19 root command files and 17 root agent files with a source twin (the finding says 20 and 18, which only fits if the README is counted), and whether Claude Code loads the repository root as a plugin from that manifest is outside-tool behaviour that was not run. Lowered from medium: long-standing state, not a new violation.

### plugins-docs L11. Agent disposition table still marks two removed agents as kept
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `docs/developer-guide/agent-dispositions.md:40` (docs)
- Evidence:
```markdown
| issue-judge-t1 | keep | Tier 1 judge of related issues for /sc:issue --create; it is named by 4 callers and no defect is tracked. | `skills/sc-issue-protocol/SKILL.md`, `skills/sc-issue-protocol/refs/create.md`, `skills/sc-issue-protocol/refs/tiers.md`, `skills/sc-issue-protocol/templates/related-issues.md` | 5: `tests/agents/test_agent_frontmatter_policy.py`, `tests/skills/test_issue_judge_agents.py`, `tests/skills/test_issue_protocol.py` ... | no |
```
- Why: README.md line 75 says release 6.5.0 removed the agents issue-judge-t1 and issue-judge-t3, and src/superclaude/agents/ holds only issue-judge-t2.md. The table rows at lines 40 and 42 still say 'keep' for both, and the opening paragraph's count of 46 agents does not match the 58 agent files now in the source folder.
- Fix: Mark the two rows as removed with the release that removed them and correct the count in the first paragraph.
- Orchestrator check: docs/developer-guide/agent-dispositions.md:40 and :42 mark issue-judge-t1 and issue-judge-t3 'keep', README.md:75 says 6.5.0 removed both, and src/superclaude/agents holds only issue-judge-t2.md; the first paragraph's total of 46 does not match the 58 agent files (59 .md files less the README) now in the folder.

### plugins-docs L12. Canonical eval validation sequence starts with a make target that does not exist
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `docs/eval/validation-commands.md:175` (docs)
- Evidence:
```markdown
make dev
```
- Why: The Makefile has no 'dev' target (its install target is 'install'), so the first step of the document's copy-and-run block fails with 'No rule to make target dev'. The document calls itself the canonical sequence an operator or CI must run.
- Fix: Change the line to 'make install'.
- Orchestrator check: docs/eval/validation-commands.md:175 reads 'make dev' and the Makefile target list (.PHONY at line 1; install at line 6) has no 'dev' target. Lowered from medium and narrowed: 'make dev' is the pre-requisite line of the section 6 'Reproducibility' block, not one of the four numbered commands the document calls canonical in section 1, all four of which name things that exist.

### plugins-docs L13. Generated contributor guide lists a missing make target and a missing test folder
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `docs/generated/contributor-knowledge-base/contributor-workflow.md:32` (docs)
- Evidence:
```markdown
make dev
```
- Why: The 'Setup and verification' block tells the reader to run 'make dev', which the Makefile does not define, and lines 22 and 40 use 'uv run pytest tests/pm_agent/ -v' although tests/pm_agent does not exist. The page says its sources are the Makefile and CLAUDE.md, and neither contains these.
- Fix: Replace 'make dev' with 'make install' and the pytest path with one that exists, or regenerate the page.
- Orchestrator check: docs/generated/contributor-knowledge-base/contributor-workflow.md:32 reads 'make dev' and lines 22 and 40 read 'uv run pytest tests/pm_agent/ -v'; the Makefile has no 'dev' target, tests/pm_agent does not exist, and a search of CLAUDE.md for 'tests/pm_agent' finds nothing.

### plugins-docs L14. Memory documents show bare python and pip commands that the repository rules forbid
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `docs/memory/WORKFLOW_METRICS_SCHEMA.md:203` (docs)
- Evidence:
```markdown
python scripts/analyze_workflow_metrics.py --period week
```
- Why: The repository CLAUDE.md says never to run 'python script.py', 'python -m' or 'pip install' directly, and a hook (block-bare-python.sh) rejects such calls. This file, docs/memory/last_session.md (lines 102, 103, 119) and docs/memory/next_actions.md (lines 22, 25, 27, 92, 131) present those forms as the commands to run.
- Fix: Rewrite the examples as 'uv run python scripts/...' and 'uv pip install ...', or mark the three files as historical records.
- Orchestrator check: docs/memory/WORKFLOW_METRICS_SCHEMA.md:203 and :217, docs/memory/last_session.md:102, 103 and 119, and docs/memory/next_actions.md:22, 25, 27, 92 and 131 show bare 'python scripts/...', 'pip install' and 'python -m venv' forms, which the Python rule at the top of CLAUDE.md forbids; src/superclaude/hooks/scripts/block-bare-python.sh exists. These are old session-memory notes, so the practical effect is small.

### plugins-docs L15. Plugin agent copies miss the tool policy and safety line added in the source
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `plugins/superclaude/agents/deep-research.md:16` (docs)
- Evidence:
```markdown
- Execute searches in parallel using approved tools (Tavily, WebFetch, Context7, Sequential).
```
- Why: The source deep-research agent has a tools list and a rule to use the Tavily server first and fall back to WebSearch and WebFetch; the plugin copy (35 lines against 92) has neither and still names a 'Sequential' tool. deep-research-agent.md is 59 lines behind in the same way, and ten persona agents (backend-architect, performance-engineer, python-expert, quality-engineer, refactoring-expert, root-cause-analyst, security-engineer, self-review, system-architect, technical-writer) lack the one line that limits codegraph use to a fresh index. src/superclaude/agents/README.md tells editors to copy every agent change to the plugin when a copy exists, and that was not done.
- Fix: Copy the 13 differing agent files from src/superclaude/agents/ to plugins/superclaude/agents/ and shrink the drift list.
- Orchestrator check: cmp shows 13 plugin agent files differ from src/superclaude/agents; plugins/superclaude/agents/deep-research.md is 35 lines with 'Sequential' at line 16 and no tools list, against 92 lines with a tools list and the Tavily-first rule in the source, and backend-architect and self-review each lack the one codegraph line. Small error in the finding: its named list has 12 files; the thirteenth is socratic-mentor.md, whose difference is a renamed heading, not the codegraph line. src/superclaude/agents/README.md:12 gives the copy rule.

