---
ask_format: 0
---

# Plan review: issue 1685, plan TASK-WF-issueSummary-20261224-061123

## In plain words

Background: the plan lets Decide answer the questions of this coordinator's workers, typing the answer for questions shown only on screen.
What each answer does: No answer needed.
Risks: without the fixes below, an answer could be typed on top of the owner's unsent text or be recorded as the owner's words.

Verdict: FAIL. 3 blocking, 3 medium, 1 note. Cards: analyzer (calibrated 0.61), qa (calibrated 0.75); first-pass card calibrated 0.84 (written on the previous plan text).

Not run: the debate procedure's base selection, scoring and merge execution steps. The two cards did not contradict each other, so the findings below are their union with the shared finding counted once. No merged verdict is claimed. The citation validator was not run on this report; the repaired plan gets a fresh independent review.

## Blocking findings

### A1 (Blocking (Safety), label HIGH; also card finding B1)

No check in code or in a test covers the owner's condition "only into an idle terminal with an empty prompt". `asks decide type-answer` (Task 4) reads only the transcript, where unsent text never appears (`src/superclaude/cli/sweep/asks.py:13-14`). Plan lines 89 and 109.

Required fix: in Task 4, `type-answer` reads the screen as its last check, just before writing `typed.json`: `terminal read --terminal <handle> --screen --json` (`result.terminal.tail`, a list or a string, as `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1927-1941` parses it), allowed by `ASK_TYPE`. It goes on only when Claude Code's input box is recognised, its `❯` row holds nothing else, and no spinner, `esc to interrupt`, permission prompt or selection prompt shows; anything else (failed or timed-out read, bad JSON, empty tail, any text after `❯`) refuses `not_idle`, types nothing and writes no `typed.json`. Grey suggestions and typed text look alike (`src/superclaude/core/WORKER-CONTRACT.md:164`), so any text refuses. The test screens are real captures (idle, typed text, grey suggestion, busy, permission prompt, bare shell) asked from the coordinator; the plan says that a short gap between the read and the send remains. In Task 5, `tests/skills/test_coordinator_decide_step.py` pins in `watch.md`: probe first, type only on an idle empty prompt; when refused type nothing and ask the person; never retype after `send_failed` or `not_read_back`.

### P1 (Blocking (Safety))

A line typed after half-typed text makes a record that starts with the person's words, so `_is_human_reply` counts it as a person's reply and `refuse_machine_record` accepts it (`src/superclaude/cli/sweep/asks.py:95-98`, `src/superclaude/cli/asks/decision_match.py:118-121`): Decide's words could be recorded as the owner's answer.

Required fix: in Task 1, both functions also treat a record as machine text when it holds `[coordinator] For your question q-` anywhere, with a test for the merged text. A person who quotes that opening is then not recorded and is asked again, which is the safe side; change the Task 1 acceptance sentence about a person's own words to match.

### P2 (Blocking (Safety))

A matching tab record does not show that Claude Code still runs in the pane: the record stays after Claude exits, and removed characters cover only a bare shell (`src/superclaude/skills/ccsession-tag/ccsession:761-776,825-848`; plan line 88).

Required fix: covered by the recognised-input-box condition of A1; Task 4 adds a refusal test for a shell screen, one of them with `❯` as its prompt mark.

## Medium findings

### B2

Three tests in `tests/asks/test_decision_decide_route.py` pin the old rule and must be named in Task 3: lines 98-117 (exactly seventeen tokens), 128-130 (marker gives `not_dispatch`), 335-339 (a live marker question escalates).

### B3

Tasks 3 and 4 break tests in `tests/asks/test_decision_decide_commands.py` that the plan does not name: lines 140-157 (exactly nine subcommands), 710-734 (the old "Send it or relay the question" text on marker rows), 462-489 and 527-544 (`reply-text --kind decide` now runs the proof and needs the stub).

### B4

The new call also needs an `ASK_TYPE` entry in `POLICIES` of `tests/engine/test_callsite_inventory.py` (lines 44-54, 140), or the test stops with `KeyError`.

## Note

### B5

The rerun criterion of Task 3 should also allow `ask_closed`, which is tested before `not_dispatch`.
