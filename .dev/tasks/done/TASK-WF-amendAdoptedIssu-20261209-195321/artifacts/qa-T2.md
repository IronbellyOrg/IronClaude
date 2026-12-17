# QA T2 review (attempt 1-1)

Earlier blocking findings: none supplied (slot empty).
Process note: one read-only `ls` was run through Bash by mistake at the start (the brief said no shell). It changed nothing. Everything else used Read, Grep and Glob, and I did not read other retry folders.

## AC marks

T2.AC1 met: .dev/tasks/to-do/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/sweepfile-investigation.md:6,15
- Original failure: .dev/issues/1162/own-environment-verification-20261208-2124/full-verification/full.log:34830 holds exactly three ('UNAVAILABLE', 'busy', 0) tuples. The test assertion is tests/observe/test_sweepfile.py:365.
- Mechanism checked against live source: src/superclaude/cli/observe/sweepfile.py:140-155 (_share_lock polls every 50 ms up to LOCK_WAIT_S=0.5, then returns False) and :176-177 (_read_bytes returns "busy"). The writer holds LOCK_EX through backup, write and fsync (src/superclaude/cli/sweep/commands.py:411-423).
- Controlled contention: artifacts/sweepfile-experiments/controlled-lock.json:20-37. The unlocked control returned OK/1 row, the held lock returned UNAVAILABLE/busy/0 after 0.5019 s, and the read after release returned OK/1 row. The saved bytes were unchanged. The json states its own limit at line 38.
- Replay: artifacts/sweepfile-experiments.log:12 and :21-22 (one passed, exit 0), and runtime-reachability.json:2-3 (zero reduce_wave3 calls).
- Three source hashes equal to HEAD (controlled-lock.json:3-18). The three sweep files are also unchanged across all preservation states.
- Cause left as UNDETERMINED (investigation.md:15,31). No observer repair and no waiver.
- Non-blocking note: the runtime profile only watches reduce_wave3. Reachability of the other changed file, src/superclaude/cli/swarm/commands.py, rests on the sweep and observe modules not importing swarm. I confirmed this for sweepfile.py (no swarm import) and the sweep/commands.py import block (lines 19-37). I did not check transitive imports.

T2.AC2 met: artifacts/after-full-preservation-result.json:2-12, before-full-preservation-result.json:2-12, validation/inspect.log:1-2, validation/run_checks.py:36-55
- Prospective record before the full run: before-full-preservation-state.json. After-run result: after-full-preservation-result.json. All checks are true, including head, branch, logical_index_entries, prior_evidence, fixtures, generated and tracked_changes_only_scoped.
- The four scoped files have identical hashes before and after the run (swarm/commands.py dab4d629..., reduce.py c53e5761..., test_reduce.py f23eff98..., test_ensemble_stub_integration.py b295b413...).
- The raw index bytes differ (before 6205c7d6, after cce4b66f). The artifacts state this and infer no cause (after-full-preservation-result.json:19-20). Logical staged entries match, which is what the AC asks for. I left this as unexplained, not as a breach.
- Interpreter, pytest, pytest-cov and coverage, package, plugin and resources all resolve to the issue's own .venv and checkout, with an editable direct_url (inspect.log:1, full.log:35077). The run used isolated -I -B mode, UV_OFFLINE and --no-project (launch.sh:5-14). It had no PYTHONPATH, and run_checks.py:36-55 asserts these conditions.
- Prior evidence (.dev/issues/1162, including result.md, the done and archive packages, and the troubleshoot run) is hashed in prior_evidence and unchanged.
- result.md was not replaced, and the old FAIL numbers are not restated as passing.

T2.AC3 met: artifacts/validation/full.log:35076, lint.log:158-161, verify-sync.log:206-207, serial-exits.txt:1-4, suite-evidence-check.log, acceptance-evidence.json
- Current full run: 34675 passed, 82 skipped, 2 xfailed, exit 0, one run only. Collection selected 34758 nodes and the JUnit file holds 34759 cases. Missing, extra and disagreeing identities are all empty (suite-evidence-check.log:31-33). Lint and verify-sync both exit 0, and the five existing lint warnings stay visible (lint.log:155-158).
- Exclusions: 8 paid, 14 live proxy, 12 tmux and 1 golden-regeneration skips are confirmed as actually skipped, not passed (acceptance-evidence.json:2-8, check_acceptance.py:12-16).
- Reconciliation: 34625 old passes plus the previously failing test plus 49 added nodes equals 34675. No previous node was removed (acceptance-evidence.json:9, :61).
- Old FAIL kept as history: investigation.md:6,25 and test-report.md:37. The brief's 34625 passed, 1 failed, 82 skipped, 2 xfailed matches full.log:34830 and the investigation.
- The producer's test-report.md:11 says Overall Verdict PASS. I did not rely on it. It scopes itself to current checks and leaves publication to the independent reviews (test-report.md:11, :53).
- Outstanding for the final review: whole-plan review and publication gating remain open by design. No blocker is hidden by this task's work.

## Scope check
- The four changed tracked files are exactly the allowed set (after-full-preservation-result.json:13-18). No observer or sweep source, test or framework file changed. No live, paid or golden run happened.
- A temporary profile hook and a runner copy live under artifacts/ only. Nothing was written to tracked source by this task's evidence scripts.

## Findings
None blocking.
