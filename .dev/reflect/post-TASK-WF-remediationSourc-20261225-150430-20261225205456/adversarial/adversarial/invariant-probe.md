# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Full text of the fault-finder's answer, with every line reference: `rounds/round2.5-fault-finder.md` in this folder. Short names: LG = `src/superclaude/hooks/scripts/launch-level-guard.sh`, WG = `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`, TG = `tests/hooks/test_launch_level_guard.py`, TW = `tests/hooks/test_launch_level_guard_worker.py`, CMP = `artifacts/t5-compare.py` in the task folder.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | `LL_PN` (the program name the send check demands) is always set before use and cannot weaken the pattern used before the change | ADDRESSED | LOW | LG:584 sets it with `LL_SA=0`; read only at LG:645 inside the `LL_SA = 1` test (LG:643); LG:628 can only move it to `orca` |
| INV-002 | state_variables | Starting a worktree-guard collection for `orca-ide` cannot erase a pending `orca` collection | ADDRESSED | LOW | `isorca` written only at WG:90, 101, 145; `!isorca[o]` at WG:145 skips the reset; later `orca` or `$` words reset as before |
| INV-003 | guard_conditions | The guard always finishes inside its time limit and returns its decision; the consensus point on the hard limit never states this precondition | UNADDRESSED | MEDIUM | Limits 5 s and 3 s (`src/superclaude/hooks/hooks.json:151`, `:111`); a hook killed at timeout lets the call go ahead (`docs/designs/sc-issue-launch-level-hook.md:219`); about 7,279 `orca-ide` words fit under the 65,536-byte cutoff (LG:537) and only 3,000 were timed (TW:100, 109) |
| INV-004 | guard_conditions | Exit code 2 in the compare run means the live hook would also have refused | UNADDRESSED | MEDIUM | CMP:125 and CMP:140 allow 10 s; the live limits are 5 s and 3 s; the log records no durations |
| INV-005 | count_divergence | The quoted totals agree with each other and with the logs | ADDRESSED | LOW | `t5-compare.log:1,311,312,382,383` (680 x 3 = 2040; 309 + 0 + 69 = 378; 0 newly allowed); 5271 passed in `t6-four-files.log:83` and the rerun; 13 patch file headers against 14 modified files |
| INV-006 | count_divergence | 2040 runs over 680 commands is the size of the evidence for the hard limit | UNADDRESSED | LOW | The 680 runs with no session record exit 0 before the scan (LG:181-186, 509), so 1360 runs can test the limit; some of the 680 strings are row labels (CMP:49-59) |
| INV-007 | collection_boundaries | The de-duplicated row list keeps every refused `orca` row and cannot shrink silently | UNADDRESSED | LOW | TG:5113 filter skips the line-continuation row (TG:1857, 4618; still refused through LG:543-544, 965); TG:5118 has no row-count check |
| INV-008 | interaction_effects | A command holding both names is decided safely in either order | ADDRESSED | LOW | LG:645, 678; pinned at TW:750-756, 773, 799-808 |
| INV-009 | interaction_effects | The missed speed test is only a gap in the pull request notes, unrelated to the hard limit | UNADDRESSED | MEDIUM | The two meet at the time limit (INV-003); the miss was 3.792 s against 3.5 s, under 5 s, passed in three later runs, and its input holds no Orca word (TG:1319), so this change is an unlikely cause (`t7-test.log:33-43`) |
| INV-010 | sufficiency_challenge | The hard limit holds at all four launch levels although the compare run covered one | ADDRESSED | LOW | Branch enumeration LG:587-637, 638-679, 683-862, 864-885, 921-943, 947-973, 160-175: every step only appends refusal classes; ESCAPE is refused at W, WA, F and FS (LG:967); the only path from refusal to allow is a hook timeout (INV-003, INV-004) |
| INV-011 | sufficiency_challenge | The three missing launch-level runs of the second-name escape test cannot differ today | ADDRESSED | LOW | All reads of `LL_LEVEL` are at LG:128, 387, 467, 878, 949, none in LG:584-678; LG:967 refuses ESCAPE at all four; no listed row holds a `git push` (the only one-level class) |

## Summary

- **Total findings**: 11
- **ADDRESSED**: 6
- **UNADDRESSED**: 5
  - HIGH: 0
  - MEDIUM: 3 (INV-003, INV-004, INV-009)
  - LOW: 2 (INV-006, INV-007)

Gate: no HIGH UNADDRESSED finding, so convergence is not blocked. The three MEDIUM items are carried into the merged verdict as warnings.
