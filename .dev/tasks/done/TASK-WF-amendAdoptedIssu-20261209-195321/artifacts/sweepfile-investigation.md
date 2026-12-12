# Sweepfile acceptance-relevance investigation

Template source: ~/.claude/skills/sc-troubleshoot-protocol/refs/report-template.md, adapted report layout only. This is the authorized implementation task's bounded investigation, not a new troubleshoot run or replacement diagnosis.

## Summary
The historical failure is a bounded lock-wait outcome, not evidence of a half-parsed document or a bad swarm reference. The saved old traceback contains exactly three ('UNAVAILABLE', 'busy', 0) reads. A controlled exclusive-lock experiment produced the same tuple after 0.5019 seconds, without changing observer/sweep code, and returned OK before locking and after release. The exact original scheduling cause remains unmeasured; no flaky or pre-existing label is assigned.

## Documentation Context
The live reader's own contract says it waits up to LOCK_WAIT_S=0.5 before reporting busy (src/superclaude/cli/observe/sweepfile.py:28-37,140-155). The publisher holds an exclusive lock through backup/write/fsync/truncation (src/superclaude/cli/sweep/commands.py:375-433). The test requires every read to be OK even though bounded busy is a represented reader result (tests/observe/test_sweepfile.py:350-366). This is a separate acceptance assumption to investigate, not authority to edit the observer test or its production contract.

## Diagnosability Context
The old log captures output tuples, not lock-acquisition timestamps, hold durations or thread scheduling. Therefore it establishes which return path fired but cannot distinguish a long writer hold, missed release windows between repeated writes, or delayed scheduling. The controlled experiment deliberately holds an exclusive lock until the read returns and does not claim to reproduce the original schedule. The one instrumented original-test rerun passed, with zero reduce_wave3 calls; profiling may change timing, so this is not a statistical flakiness result.

## Diagnosis
Verified mechanism: _share_lock retries nonblocking shared locking at 50 ms intervals until its deadline, returns False, _read_bytes returns (None, 'busy'), and read_sweep maps that to UNAVAILABLE with zero rows (sweepfile.py:140-177,317-344). No parse retry is entered for busy. Verified scope: the reader, writer and original test are byte-identical to HEAD, and the tested observer path does not invoke the changed shared reducer. The historical failure predates the shared-reducer correction. There is no supported causal source-code fix in issue1162's scope. Original timing cause: UNDETERMINED; no new repair or gate waiver follows from a passing rerun.

## Evidence
- Original saved failure: .dev/issues/1162/own-environment-verification-20261208-2124/full-verification/full.log:34826-34852, specifically the three busy tuples at line 34830. Historical totals remain 34625 passed, 1 failed, 82 skipped, 2 xfailed.
- Source byte comparisons: ./sweepfile-experiments/controlled-lock.json:3-18, all three paths equal HEAD; no checkout/rebase/reset was used.
- Negative control, deliberate contention and recovery: ./sweepfile-experiments/controlled-lock.json:20-38. Control OK/1 row, busy UNAVAILABLE/0 rows at 0.501894 seconds for the configured 0.5-second wait, recovery OK/1 row, saved bytes unchanged.
- Actual original test attempt: ./sweepfile-experiments.log:10-22, one passed, exit 0. ./sweepfile-experiments/runtime-reachability.json:2-5 records no reducer calls, including reader/writer threads. The exact instrumenting source is ./investigate_sweepfile.py.
- Prospective before-full preservation: ./before-full-preservation-result.json. Only the four allowed source/test paths differ from the initial baseline; old evidence, generated/settings fixtures, HEAD/branch and logical index entries match. Raw index bytes differ, with no cause inferred.

## Proposed Fix
No observer source or test repair is authorized or made. Retain the finding as a separate acceptance concern. The one full current suite and complete Make checks have now passed in ./validation/ (34675 passed, 82 skipped, 2 xfailed, all three commands exit 0); any failed, unavailable or unexplained acceptance gate still blocks publication. A green new run can be reported as current evidence, but cannot erase the historical failure or establish its exact timing cause.

## Risk + Rollback
Residual risk is recurrence of a bounded busy result under concurrent reads/writes. There is no observer change to roll back. Do not increase the wait, suppress busy, weaken the test or rerun until green under this issue. The shared reducer change is separately covered by the real fresh/resume/reflect witnesses and confinement-before-effects tests.

## Grounding Gaps
The original failing run lacks per-lock and per-thread timing. Global full-suite scheduling or resource effects are not reconstructed. One instrumented passing attempt is not a guarantee of repeatability. Historical diagnosis statuses and waiver remain unchanged.

## Next Steps
The single full-suite run, complete Make lint/sync and prospective preservation finished successfully; the actual output and identity/authorization accounting are in ./validation/test-report.md and ./validation/suite-evidence.json. Obtain fresh independent task and whole-plan reviews next. If a real gate remains red or unresolved, report that blocker without publication or an unrelated observer fix.
