# Evidence validation (evidence-validator agent, persisted by the orchestrator)

The validator had only Read, Grep and Glob, so it returned this table in its reply; the parent wrote it here.

Result: 14 VERIFIED, 0 DROP. Claims (a) to (i) hold. citations_dropped = 0.

| # | Citation | Verdict | Note |
|---|---|---|---|
| 1 | plan line 33 | VERIFIED | The padded `instructions` record comes first (300 KiB), then one human `user` record and two `assistant` records, none after them. Case 2 pads to `TRANSCRIPT_TAIL + 1` and asserts `tail_complete is False` and `ask_coverage_unknown is True`. |
| 2 | plan lines 38-39 | VERIFIED | Line 38 "with the assertion on `tail_complete` or `ask_coverage_unknown`"; line 39 "the new test passes for both of its cases". |
| 3 | src/superclaude/cli/sweep/asks.py:329-335 | VERIFIED | `has_human_reply` is `any(_is_human_reply(r) for r in parsed if _usable(r))`. |
| 4 | src/superclaude/cli/sweep/probes.py:947 | VERIFIED | `ask_coverage_unknown=readable and not complete and not saw_reply,`. |
| 5 | src/superclaude/cli/sweep/probes.py:972-980 | VERIFIED | `read()` seeks to `size - TRANSCRIPT_TAIL`, drops the partial first line, returns `False`; else reads the whole file and returns `True`. |
| 6 | source.md:18 | VERIFIED | "1.28 to 1.44 MB with 41 lines or fewer"; the validator counted 28, 34, 35, 41, 41, 48, 53 lines, so F6's range holds. |
| 7 | source.md:31 | VERIFIED | Start of R1, "Prove the cause with a free test". |
| 8 | plan line 61 | VERIFIED | Lower to 2 MiB, then 1 MiB if needed. |
| 9 | plan line 86 | VERIFIED | C1 appends "before the assertion"; C3 only "append each pass summary to the same note", no position. |
| 10 | tests/paid/test_terminal_asks_real.py:425-429 | VERIFIED | `relay_pass_summary()`, `assert code == 0`, `c3_pass_clean(summary)`, sleep. |
| 11 | tests/paid/test_terminal_asks_real.py:94-99 | VERIFIED | `except AssertionError:` calls `case_failed()` and re-raises; other errors are not counted. |
| 12 | tests/paid/harness.py:524-534 | VERIFIED | `relay_pass_summary` typed `tuple[int, dict | None]`; docstring says a pass with no summary gives `None`. The code that produces `None` is `parse_relay_summary`, tests/paid/harness.py:226-244 (added to F4's evidence). |
| 13 | src/superclaude/cli/sweep/report.py:915-919 | VERIFIED | `"complete": not unknown and not unscanned`. |
| 14 | tests/paid/budget.py:40-49 | VERIFIED | Names the five `IRONCLAUDE_PAID_*` variables; the function that reads the environment is `limit()` from budget.py:52. |

Not checked by the validator: that `_is_human_reply` accepts the fixture's `user` record (the orchestrator confirmed this earlier from asks.py:76-85 and tests/sweep/test_asks.py:450-455).
