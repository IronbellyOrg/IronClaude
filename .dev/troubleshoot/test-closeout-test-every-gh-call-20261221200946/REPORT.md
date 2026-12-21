# Troubleshoot Report

**Target**: Closeout test `test_every_gh_call_names_the_origin_repository_and_the_files_carry_repo` failed once on Python 3.10 CI and passed on rerun (issue 1022); confirm with repeated runs before and after the fix
**Type**: test
**Tier reached**: 1
**Confidence**: 0.9 (orchestrator inline estimate; no independent calibrator ran, see Grounding Gaps)
**Status**: partial <!-- partial because the independent calibrator and evidence-validator subagents did not run (worker brief forbids subagents); the diagnosis itself is evidence-backed -->
**Escalation reason**: none
**Test is wrong**: false
**Behavior is documented**: n/a
**Doc context card**: null (Wave 1.5 not run as a subagent fan-out; see Grounding Gaps)
**Duration**: about 1000 seconds
**Date**: 2026-12-21T20:27:00Z

---

## In plain words

Background: A closeout test failed once on CI and passed when rerun. The cause is a small timing race in the old `settle.sh`, which pull request 1018 already removed. This run repeated the two named tests 50 times on the failing commit and 50 times on today's code, and probed the race directly.
What each answer does: No answer needed. No production change is proposed, so there is nothing for a person to approve.
Risks: Passing runs never prove a rare timing fault is absent. The remaining risk is a different, unseen cause; no run here found one.

## Summary

The refusal text in the issue (`PR #34 is cited with a file the evidence does not list: a.py`) comes from a `printf ... | grep -Fxq` pipe under `set -o pipefail` in the old `settle.sh`. When `grep -q` matches and exits before `printf` has finished writing, `printf` is killed by SIGPIPE, the pipeline reports failure and a valid verdict is refused. The direct probe shows this fails about 1 time in 30,000 for a 95-byte table and about 27% of the time for a 56 KB table, under CPU load; the here-string form that replaced it failed 0 of 60,000 calls. The 50 local reruns of the two named tests passed on both the failing commit and today's code, which fits a rare race that CI load exposed once. No remaining cause was found, so no code change is proposed.

## Documentation Context

- **Relevant refs**: `.dev/issues/1022/accuracy-check.md`, issue 970 and pull requests 1018 and 1025 as quoted there
- **Documented behavior**: a verdict that cites a file the evidence lists must be accepted; one that cites an unlisted file must be refused
- **Restrictions honored**: no test weakened, no coverage removed
- **Restrictions overridden**: None
- **Card path**: not written (see Grounding Gaps)

## Diagnosability Context

**Verdict**: sufficient
**Complexity classification**: non-trivial
**Captured-bytes (failing run)**: n/a (original CI log not replayed)

The failing run is reproduced in effect by the control run (the refusal text is identical) and by the direct probe, so no extra instrumentation was needed. The gap is that the original CI log itself was not re-read.

## Diagnosis

**Root cause**: The old `settle.sh` line `printf '%s\n' "$table" | grep -Fxq -- "F$TAB$num$TAB$f"` is an early-exit pipe under `pipefail`: `grep -q` exits on the first match, the writer can then die of SIGPIPE, and the pipeline's non-zero status is read as "file not listed". Pull request 1018 replaced it with a here-string.

**Cause class**: shell race (SIGPIPE on an early-exit reader behind a writer pipe under pipefail)

**Detailed explanation**: the failing CI commit `b163e9b9a` does not contain pull request 1018 (17 commits of the fix merge are missing from it; checked with `git log`). On that commit the pipe is at `settle.sh:586` (checked with `git show b163e9b9a:...settle.sh`). Today's code reads the table by here-string at `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:639`, so there is no writer to kill. Other `printf | reader` pipes left in the scripts read all their input, except `jq ... | head -n 1` at `settle.sh:819`, which reads a one-line title and cannot be cut off mid-write in practice.

## Evidence

1. `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:639` — `if ! grep -Fxq -- "F$TAB$num$TAB$f" <<<"$table"; then` (current, no pipe)
2. Old code at the failing commit, `git show b163e9b9a4a90532124d59ec5b426b926c612429:src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` line 586 — `if ! printf '%s\n' "$table" | grep -Fxq -- "F$TAB$num$TAB$f"; then`
3. Command: `git log --oneline b163e9b9a..8fbd14994 | wc -l` printed 17, and `git log --oneline 8fbd14994..b163e9b9a | wc -l` printed 4, so the failing commit predates the fix merge `8fbd14994`
4. Stress, before arm: the failing commit's script and test, two named tests (14 cases), 50 fresh pytest processes, 8 at a time: 50 of 50 runs passed (`stress/before-b163-results.txt`)
5. Stress, after arm: today's code, same tests, same method: 50 of 50 runs passed (`stress/after-head-results.txt`)
6. Stress, large evidence on today's code: `tests/skills/test_closeout_protocol.py:2903`, `:2930` and `:1632` (the early-exit-pipe source scan, which asserts none remain at `:1668`), 50 runs, 50 of 50 passed (`stress/after-head-large-evidence-results.txt`)
7. Control: today's tests run against the old script fail deterministically with the issue's exact message — `settle: verdict refused: PR #34 is cited with a file the evidence does not list: a.py` — 4 failed, 4 passed (`stress/control-new-tests-on-old-script.txt`)
8. Direct probe `stress/pipe-probe.sh`, 20 workers x 1500 iterations, first-line match (output in `stress/pipe-probe-output.txt`): 95-byte table, pipe form failed 1 of 30,000, here-string 0; 56 KB table, pipe form failed 8,184 of 30,000, here-string 0

## Proposed Fix

No code change is needed: the cause was removed by pull request 1018 and its plugin copy by pull request 1025, and tests already cover it (`tests/skills/test_closeout_protocol.py:1632`, `:2903`, `:2930`). The one open question of the issue, whether the fix for issue 970 removes this failure, is answered by evidence items 2 to 8.

**Files to change**: none.

**Test to verify**: the two named tests already pass 50 of 50 on today's code (item 5).

## Alternative Fixes Considered

- Extend the early-exit-pipe source scan to `branch-landed.sh`: rejected, no such pipe exists there (searched `scripts/` for `| grep -q`, `| head` and `| awk ... exit`), so it would be speculative.
- Retry the test on failure: rejected, it would hide the very race the test guards.

## Risk + Rollback

Nothing is applied, so nothing to roll back. Watch the CI history for the two tests; a new failure with a different message would be a new cause.

## Grounding Gaps

- The original CI job log (run 46623890977) was not replayed; the cause is inferred from the identical refusal text, the commit ancestry and the probe, not from that log.
- The 50 local reruns on the failing commit passed, so the race did not reproduce through the full tests; only the direct probe shows it.
- Worker brief forbids subagents, so Wave 1.5 and 1.6 branches, the root-cause-analyst, the confidence-calibrator and the evidence-validator did not run. Citations above were checked by hand against the files and commands named; this is why Status is partial.
- The probe's 12,000-line case overflowed the shell argument limit and produced no result; the 6-line and 3,000-line cases are valid.

## Next Steps

1. Put these numbers in the pull request and let the owner close issue 1022's question with them.
2. No `/sc:implement` step: no plan was built because no code change is proposed.
