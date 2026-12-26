```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.78
citations_total: 24
citations_revalidated: 24
citations_dropped: 0
citations_inferred: 12
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the review of the plan for issue 1742 (eight faults in the Jev trial script) before any code is written. Two reviewers on different models read the plan against the issue summary, and a debate merged their cards. The verdict is FAIL with two blocking findings; both are faults in the plan's own acceptance checks, not in its design.
What each answer does: No answer needed. The plan workflow repairs the two blocking findings on a copy of the plan and reviews the repair.
Risks: If the plan were implemented as written, Task 8 could not meet its own acceptance check, and Task 6 could pass with a fix that wrongly labels every reply of undeclared length as a network failure.

> **Citation budget: sampled mode**
> - `citations_revalidated: 24`: every citation was re-read (the sample is the whole set).
> - `citations_dropped: 0`
> - `citations_dropped_extrapolated: 0`
>
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## Verdict

FAIL: 2 blocking findings, 0 Medium, 4 Notes. Both reviewers found the two blocking findings independently (cluster agreement 1.0); the debate converged on all 8 diff points.

## Coverage

- Parsed requirement ids: REQ-1742001 and REQ-1742002, both named on the `Covers:` line of all 8 tasks (`coverage_pct` 1.0).
- Inferred rows: 12, none matched by the word-overlap rule, so `coverage_pct_union` is 0.1429 and `coverage_degraded` is `parsed-sparse`. That is why this review ran at Tier 2.
- [INFERRED] By meaning each of the 12 rows has a task: the eight faults map one to one to Tasks 1 to 8. Reviewer 2 and the debate confirmed this reading; it is not a mechanical match.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "Fix each of eight faults in the Jev trial script with a test, or record it as accepted." | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/source.md:34 | no word match (ratio=0.44); [INFERRED] covered by meaning, nearest Task 4 |
| INF-002 | "The first and most serious: running the switch-on command `arm` again while the trial is paused switches it back on and rewrites the stored settings." | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/source.md:34 | no word match (ratio=0.53); [INFERRED] covered by meaning, nearest Task 1 |
| INF-003 | "The others concern a misleading `skipped` line, lost figures when the trial lock is busy, a wrong failure label for a cut-off reply, an empty `--draft` value, the saved score limit not being used, partial token and cost figures counted as known, and two filings getting the same position number." | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/source.md:34 | no word match (ratio=0.38); [INFERRED] covered by meaning, nearest Task 5 |
| INF-004 | "Preserve stored readings when arming a paused trial and handle an explicitly empty draft; assume both cases should reject the call without changing trial state." | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/source.md:18 | no word match (ratio=0.35); [INFERRED] covered by meaning, nearest Task 1 |
| INF-005 | "Cover paused-trial rearming and empty drafts, checking that settings and readings remain unchanged." | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/source.md:19 | no word match (ratio=0.45); [INFERRED] covered by meaning, nearest Task 1 |
| INF-006 | "Correct saving under lock contention and prevent reused filing positions after a foreign filing is removed; assume requests must not silently escape the saved accounting." | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/source.md:20 | no word match (ratio=0.25); [INFERRED] covered by meaning, nearest Task 3 |
| INF-007 | "Reproduce lock contention and interleaved filing removal with controlled timing, then check saved accounting and unique positions." | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/source.md:21 | no word match (ratio=0.38); [INFERRED] covered by meaning, nearest Task 3 |
| INF-008 | "Make filing outcomes reflect failures after recording or sending, and verify interrupted replies; assume an interruption that cannot be distinguished from invalid JSON may be explicitly recorded as an accepted limitation." | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/source.md:22 | no word match (ratio=0.20); [INFERRED] covered by meaning, nearest Task 5 |
| INF-009 | "Cover failures before and after requests launch and a cut-off reply without declared length, recording any accepted classification limit." | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/source.md:23 | no word match (ratio=0.50); [INFERRED] covered by meaning, nearest Task 6 |
| INF-010 | "Apply the saved score limit consistently to the list and coverage, and distinguish partial usage and costs from fully known totals." | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/source.md:24 | no word match (ratio=0.36); [INFERRED] covered by meaning, nearest Task 7 |
| INF-011 | "Check a saved limit different from the code default and mixed successful and partly failed usage and cost reporting." | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/source.md:25 | no word match (ratio=0.38); [INFERRED] covered by meaning, nearest Task 7 |
| INF-012 | "Run the requested trial tests and applicable regression checks, and confirm all eight points have a test or explicit acceptance; assume no changes outside the two allowed files are needed." | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/source.md:26 | no word match (ratio=0.35); [INFERRED] covered by meaning, nearest Task 1 |

## Findings

### F1. Blocking (Decision): Task 8 breaks a test the plan says passes unchanged

- **Location:** .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/TASK-WF-issueSummary-20261225-035512.md:149-157
- **Evidence:** the shared fixture holds a filing that was not run but has input tokens and a cost (tests/skills/test_issue_jev_trial.py:733); the report test expects "known for 3 of 20" on the cost line (tests/skills/test_issue_jev_trial.py:760) and the input token line (tests/skills/test_issue_jev_trial.py:767). Under Task 8 both become "at least ... (complete for 2 of 20, partial for 1)".
- **Consequence:** the acceptance line "passes unchanged" cannot be met; correcting it changes a named acceptance check and the test edits Task 8 requires.
- **Fix:** Task 8 updates those two expected strings and its acceptance line says so; the output token line stays and keeps proving the old wording.

### F2. Blocking (Missing): Task 6 has no check that a complete reply of undeclared length stays ok

- **Location:** .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/TASK-WF-issueSummary-20261225-035512.md:117-122
- **Evidence:** the stand-in server adds a declared length to every normal reply (tests/skills/test_issue_jev_trial.py:374), so the two existing tests the plan cites never send a reply without one.
- **Consequence:** a fix that labels every reply of undeclared length as `network` would pass every listed check.
- **Fix:** add a second new test through the raw-reply hook: a complete valid reply, no length header, no chunking, expects `ok`. It is a guard that passes before and after the change; only the cut-off test fails first. The fix should catch `ValueError`, because a reply cut inside a multi-byte character raises `UnicodeDecodeError`.

### F3. Note: Task 5's new line does not match the test file's allowed-line pattern

- **Location:** .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/TASK-WF-issueSummary-20261225-035512.md:97-104
- **Evidence:** the pattern at tests/skills/test_issue_jev_trial.py:856-859 has no `count unavailable` form, and the `_start` helper enforces it. The plan should say to extend the pattern.

### F4. Note: Task 4's "no request" check is timing dependent

- **Location:** .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/TASK-WF-issueSummary-20261225-035512.md:83-86
- **Evidence:** the sender is a separate process, so an empty request list right after `start` proves little. Replace `jev.launch` with a recorder that must stay empty.

### F5. Note: Task 1 leaves a crash window the Constraints do not name

- **Location:** .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/TASK-WF-issueSummary-20261225-035512.md:23 and .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/TASK-WF-issueSummary-20261225-035512.md:34
- **Evidence:** settings written, check not yet marked used, then a later pause still rewrites the stored settings. State the limit, or mark the check used when `arm` finds the settings file.

### F6. Note: Task 7's fallback for an unusable saved limit has no test

- **Location:** .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/TASK-WF-issueSummary-20261225-035512.md:131-138
- **Evidence:** the acceptance list names the fallback but neither new test covers a text value.

## Follow-up candidates

F3, F4, F5 and F6 are recorded, not repaired by the plan workflow (the reviewers labelled them MINOR). The implement step reads this report and can apply them inside the tasks they belong to.

## Run notes

- Reviewers: analyzer on claude-sonnet-5-6, qa on the haiku alias (pinned claude-haiku-5-5, observed gpt-6.1-sol; identity mismatch recorded). Calibrator and merge judge: claude-opus-5-6. No Fable model reviewed, calibrated or judged.
- Blind calibration: Tier 1 card 0.79, reviewer 1 card 0.81, reviewer 2 card 0.75; the header value is their mean, 0.78.
- Debate artifacts: .dev/reflect/pre-issue-1742-20261225035842/adversarial/adversarial/; merged card: .dev/reflect/pre-issue-1742-20261225035842/adversarial/merged-output.md.

## Inferred-claim audit

- `citations_inferred: 12`
- Inferred-fraction: `12 / 24` = 0.50

## Recommendations

### Recommendation R-001: Correct Task 8's acceptance check

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/TASK-WF-issueSummary-20261225-035512.md
- **Change:** Task 8 states that the two expected strings of the existing report test change, and drops "passes unchanged" for that test.
- **Verifier:** re-read of the Task 8 acceptance lines; later, `uv run pytest tests/skills/test_issue_jev_trial.py`.
- **Linked deviation(s):** F1
- **Priority:** P0

### Recommendation R-002: Add the complete-reply guard test to Task 6

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261225-035512/TASK-WF-issueSummary-20261225-035512.md
- **Change:** Task 6 adds a test for a complete valid reply of undeclared length that expects `ok`, and words its failing-first line for the cut-off test only.
- **Verifier:** re-read of the Task 6 test paragraph and acceptance lines.
- **Linked deviation(s):** F2
- **Priority:** P0
