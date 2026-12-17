# Evidence validation (evidence-validator agent, persisted by the orchestrator)

The validator had only Read, Grep and Glob, so it returned this table in its reply; the parent wrote it here.

Result: 11 VERIFIED, 0 DROP. Claims (a) to (e) hold. Citations_dropped = 0.

| # | Citation | Verdict | Note |
|---|---|---|---|
| 1 | tests/paid/test_terminal_asks_real.py:100-101 | VERIFIED | `finally:` then `suite.save(name, suite.notes)` inside `case`. |
| 2 | tests/paid/test_terminal_asks_real.py:125-126 | VERIFIED | Line 125 `wait_relay`, line 126 `check_scan`. The `coordinator_tools` line is Task 4's planned insertion (plan line 75), not existing code. |
| 3 | tests/paid/harness.py:750-771 | VERIFIED | `Suite.save`. Screens are written (not copied) when the handle is set and readable; a transcript is copied only if the file exists. |
| 4 | tests/paid/harness.py:622-631 | VERIFIED | `Suite.wait_relay`. |
| 5 | tests/paid/harness.py:90-98 | VERIFIED | `COORDINATOR_BRIEF`, ends "Never stop and never answer a question yourself." |
| 6 | tests/paid/budget.py:37 | VERIFIED | `MAX_FAILED_CASES = 2`. |
| 7 | source.md:31 | VERIFIED | The pull request constraint. |
| 8 | source.md:32 | VERIFIED | Three UNVERIFIED items; the plan (line 24) names two. |
| 9 | source.md:24 | VERIFIED | R5 asks for "the first-time gates"; the word "table" comes from E4 at source.md:14. |
| 10 | plan line 22 | VERIFIED | "the executor commits nothing and opens no pull request". |
| 11 | plan line 75 | VERIFIED | Task 4 body. |

Claims: (a) wait_relay before check_scan: holds (125, 126). (b) `case` saves in a finally: holds (100-101). (c) Suite.save copies screens and transcripts: holds, conditionally. (d) MAX_FAILED_CASES = 2: holds. (e) delivered_within_limit not called from C0 and C3: holds; calls at 318, 378, 525, 601, 662 (C1, C2, C4, C5, C6).
