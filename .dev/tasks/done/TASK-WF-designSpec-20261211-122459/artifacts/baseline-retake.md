# Baseline retake after the ask-net merge (2026-12-11)

Reason: the owner's order (`./owner-order.md`) put the ask-net plan of issue 1285 first. This plan resumes from its merge commit `68b0ad5cfa7e607432964f0e79e6ef27e9e51429` (pull request 1300), to which the coordinator fast-forwarded this worktree.

What changed in `./`:
- `baseline-sha.txt`, `baseline-collected.txt` and `baseline-failing.txt` now describe `68b0ad5cf`. They keep the layout of the first records (10 header lines, then the ids; 4 header lines, a blank line, then the 28 failing ids), so the Task 1 evidence lines of the ledger still point at the same kinds of content.
- The first records, taken at `cfb2db6333b4ae05d137c466311ef6362b8e99cf`, are kept unchanged in `./baseline-cfb2db6/`. The Task 1 `complete` line of `../progress.md` was written against them and is not edited (the ledger is append-only).

Results on `68b0ad5cf` (the two Task 3 test files left out of the runs):
- Whole tree: 35355 ids collected; 17 failed, 35254 passed, 72 skipped, 2 xfailed, 11 errors in 1974.45 s.
- The 28 failing ids are the same 28 as at the first base; each failed the same way on its one rerun.
- 26 ids of the first record are gone and 178 are new, because the pull requests merged before 1300 rewrote tests (details at the end of `./baseline-failing.txt`).
- `make lint` rc=0; `make verify-sync` rc=2 (the same unsynced mirror drift as before).
- `pytest -m paid_real`: 9 skipped (neither opt-in switch set).

Task 3 re-run on the merged code: `tests/asks/test_failclosed_sentinels.py` and `tests/asks/test_sentinel_pins.py` give 17 passed; all of `tests/asks` gives 116 passed. `("orchestration", "run-current")` is still in `probes.ALLOWED_ORCA` (`src/superclaude/cli/sweep/probes.py:63`), the handler of `relay.check` (`src/superclaude/cli/asks/relay.py:355`) still names exactly `LockTimeout, OSError, ValueError, KeyError, TypeError`, and the `net.PROMPT` sha256 is unchanged.

Plan facts that moved with the merge (used by Task 2): `ASK_SOURCE_PREFIXES` is at `src/superclaude/cli/sweep/report.py:86` (the plan says 84); `relay.py` now also reads `ask_coverage.excluded_rows` (`relay.excluded_rows`, issue 1285).
