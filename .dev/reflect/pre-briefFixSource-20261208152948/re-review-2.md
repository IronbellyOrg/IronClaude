review: 2 of 3

# Re-review 2 of 3: TASK-WF-briefFixSource-20261208-155625 against baseline TASK-WF-briefFixSource-20261208-152701

Reviewer: reflect-reviewer (read-only). Persisted by the orchestrator from the reviewer's reply (condensed: the verbatim BEFORE/AFTER evidence block is the 12-line diff in /tmp/ironclaude-t16-a2/rereview-diff.txt, summarised here).

Verdict: **FAIL**. F1 is resolved; one new blocking finding N1 sits in the replacement text. The orchestrator re-read tests/paid/harness.py:445-453 and :618-620 and confirmed N1's mechanism.

## Step 1: evidence block (summary)

BEFORE (baseline): Task 4 body set `notes["coordinator_tools"]` in `delivered_within_limit` right after `scan = timing.check_scan(...)`; its acceptance tested "after delivered_within_limit fails with no relay message".
AFTER (candidate): Task 4 body sets `suite.notes["coordinator_tools"] = timing.tool_names(suite.coordinator_transcript())` in the `finally` of `case` just before `suite.save(name, suite.notes)`, when `suite.coordinator is not None`, and says "`tool_names` never raises, so the `finally` cannot hide the case's own error. `delivered_within_limit` is not changed."; its acceptance is a free test through the real `case` context with the menu `HarnessError`.

## F1 prior blocking finding: resolved

The recording now happens where every case ends (C0 and C3 included); `suite.notes` is the dict `Suite.save` writes (harness.py:750-755); a `HarnessError` in the body sets `suite.halted` and reaches the `finally` (test_terminal_asks_real.py:91-101). No contradiction with Task 3 or Task 5.

## N1 (Blocking, Decision): the stated reason is false, and following the text can lose the case evidence

- Anchor: "`tool_names` never raises, so the `finally` cannot hide the case's own error."
- The `finally` evaluates `suite.coordinator_transcript()` first (harness.py:618-620: `self.coordinator.transcript or self.transcript(self.coordinator)`). When the coordinator session's `transcript` is not resolved yet, `Suite.transcript` waits up to 120 s and raises `HarnessError("no transcript for session ...")` (harness.py:445-453). Only that call sets `session.transcript`; nothing in `setup` does.
- An early failure before any coordinator call (for example a `BudgetStop` at `suite.check_budget(name)` in the first case) reaches the `finally` with the transcript unresolved. The new `HarnessError` then replaces the original error and `suite.save(name, suite.notes)` never runs, so no case JSON or screens are written. The `case` docstring says the evidence is written "whatever the outcome".
- The acceptance test misses it: it uses a resolved transcript or `suite.coordinator` None, never an unresolved transcript.
- Fix: read only the already-known path (`suite.coordinator.transcript` when set; leave the key out otherwise), or catch `HarnessError` around the `coordinator_transcript()` call; add a free-test branch for an unresolved transcript that checks the original error propagates and the case JSON is still written.

## What was covered

The 12-line diff, the Task 3, 4 and 5 text, `case` (test_terminal_asks_real.py:81-101) and its call sites, `delivered_within_limit`, `Suite.save`, `Suite.transcript`, `Suite.coordinator_transcript`, `Suite.wait_relay`, `timing.records`. Not rechecked: F2 to F9; the fake suites in tests/paid/test_harness.py near lines 1543 and 2170.

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"id": "N1", "severity": "MAJOR", "blocking": true, "category": "Decision", "anchor": "`tool_names` never raises, so the `finally` cannot hide the case's own error.", "refs": ["tests/paid/harness.py:618-620", "tests/paid/harness.py:445-453", "tests/paid/test_terminal_asks_real.py:81-101"], "claim": "The finally calls suite.coordinator_transcript(), which waits up to 120 s and raises HarnessError when the coordinator transcript is unresolved (for example a first-case BudgetStop). The new error replaces the case's own error and suite.save is skipped, so the case JSON is lost; the stated reason is false and the acceptance test does not cover an unresolved transcript."}
```
