# Open Medium findings, restated in the findings-block form

The same findings as `REPORT.md` (B2 to B4) and `re-review-2.md` (F1, F2), written so the repair tool can read them. Nothing is added or regraded.

- B2: in Task 3, name the three tests of `tests/asks/test_decision_decide_route.py` that pin the old rule and must change: lines 98-117 (exactly seventeen tokens), 128-130 (a marker question gives `not_dispatch`), 335-339 (a live marker question escalates).
- B3: in Tasks 3 and 4, name the tests of `tests/asks/test_decision_decide_commands.py` that must change: lines 140-157 (exactly nine subcommands), 710-734 (the old "Send it or relay the question" text on marker rows), 462-489 and 527-544 (`reply-text --kind decide` now runs the proof and needs the stub).
- B4: in Task 4, `ASK_TYPE` is also added to `POLICIES` of `tests/engine/test_callsite_inventory.py` (lines 44-54, 140).
- F1: in Task 4, the screen read is a second Orca call and needs its own `CALLS` row in `tests/engine/test_callsite_inventory.py` (lines 125-127); the terminal handle pattern is strict, so it does not match the paid harness's read (`tests/paid/harness.py:521`).
- F2: in Task 4, one of the bare-shell screen captures is taken from a pane right after Claude exits, so a leftover input box above the shell prompt is covered.

## Findings block

```findings-v1
{"id": "B2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "`tests/asks/test_decision_decide_docs.py` pins the new token count and passes", "refs": [], "claim": "Three route tests pin the old rule and are not named."}
{"id": "B3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "cover each refusal of `type-answer`", "refs": [], "claim": "Commands tests that Tasks 3 and 4 break are not named."}
{"id": "B4", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "to `CALLS` and `SEND_SITES` in `tests/engine/test_callsite_inventory.py`", "refs": [], "claim": "POLICIES also needs ASK_TYPE."}
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "reads the screen with `terminal read --terminal <handle> --screen --json`, allowed by `ASK_TYPE`", "refs": [], "claim": "The screen read is not named among the call inventory changes."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Real captures of a bare shell, one of them with `❯` as its prompt mark, refuse `not_idle`", "refs": [], "claim": "No shell capture is required from a pane where Claude just exited."}
```
