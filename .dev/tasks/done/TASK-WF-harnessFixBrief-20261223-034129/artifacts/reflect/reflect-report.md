# Pre-execution review: plan TASK-WF-harnessFixBrief-20261223-034129

## In plain words

Background: this checks, before any code is written, that the plan for the paid test harness fix covers what was asked.
What each answer does: No answer needed.
Risks: the C4 case launches its worker with no retry, so a Claude Code self-update at that moment would still fail C4 (outside this fix).

## Verdict

PASS (with notes). Tier 1, quick depth. The source has no requirement ids, so all 10 requirements were read from its text and each is covered by Task 1, Task 2 or the Constraints.

`coverage_degraded: parsed-sparse` would normally send this to a second reviewer tier; the explicit quick depth of this run overrides that.

## Checked against the code

- The retry loop reads the whole screen on every attempt: `tests/paid/harness.py:457-469`.
- Every typed launch line holds the session id: `tests/paid/harness.py:290`.
- The existing retry test replaces the screen text on each read and counts 1, 2 and 3 sends: `tests/paid/test_harness.py:389-428`. It holds no session id, so the planned fix leaves it valid.
- Admission refuses when spend plus the expected cost exceeds the admit limit, or the calls reach the call limit: `tests/paid/budget.py:187-199`.

## Scores and checks

- Blind calibration of the review card: 0.66 (citation grounding 0.70, coverage 0.80, classification clarity 0.80, risk coverage 0.60, actionability 0.40). Below 0.85: the quick depth of this run stops here anyway, so read the pass with that in mind.
- Citation check: 20 checked, 0 unfounded. No tests or commands were run by either check.

## Findings

- F2 Note: the cause rests on timing in the saved evidence; the error line itself was not saved, as `source.md` says.

Finding counts: blocking 0, label_high 0, medium 0, note 1.

## Follow-up candidates (outside this plan)

- The C4 case types its worker launch once with no retry (`tests/paid/test_terminal_asks_real.py:491-494`), so a Claude Code self-update at that moment would fail C4 in the paid rerun. Action: tell the coordinator, who decides whether it becomes its own change. The review card lists it as F1 Medium; it is not counted here because no plan text is wrong and the task asks for the double start only.
