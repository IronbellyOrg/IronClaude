```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 1
confidence_calibrated: 0.68
citations_total: 5
citations_revalidated: 5
citations_dropped: 6   # wrong line numbers in the first draft, corrected before publishing
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: null
```

## In plain words

Background: pre-execution review of the plan that explores why the recorder's token sums differ from the client's running total.
What each answer does: No answer needed; the two blocking findings go to the repair step.
Risks: without the repairs the rule may never reach the coordinator, and an explored session could belong to a package later used for testing.

## Findings

F1, Blocking (Missing): the order asks for one proposed rule sent to the coordinator, and the plan's goal says so (plan line 16), but no task or acceptance criterion sends it (plan lines 59 to 68). Fix: add an acceptance criterion to Task 3 that the rule is sent to the coordinator with the gap per token kind.

F2, Blocking (Decision): Task 2 rejects only sessions that write a record line "for any finished package" (plan line 49). A session writing the record of a still-open package passes, and that package can later be one of the 12, against the source line that sessions outside the 12 keep the test set unseen (`source.md` line 7). A package's sessions are those that write its record (`.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:111`). Fix: reject every session with a call that writes any `progress.md`, finished or not.

F3, Note: "newest first from survey.session_paths" (plan line 49) also returns helper files (`.dev/eval-workspaces/exp-cost-recording/expcost/survey.py:26`). Fix: say session files only.

A first version of this review held another finding (that a session which only mentions a package counts for it). Calibration showed it false: the mention is filtered by the record-write check at `realcheck.py:111`. It was dropped.

## Coverage

All source requirements map to a task except the sending of the rule (F1).

## Inferred-claim audit

- `citations_inferred: 0`

## Recommendations

### Recommendation R-1: add the sending of the rule to Task 3

- **File:** the plan
- **Change:** one acceptance criterion in Task 3
- **Verifier:** Read Task 3
- **Priority:** P0

### Recommendation R-2: widen the session exclusion

- **File:** the plan
- **Change:** Task 2 selection rejects any `progress.md` write and takes session files only
- **Verifier:** Read Task 2
- **Priority:** P0

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"No task sends the proposed rule to the coordinator.","refs":[],"citations":[{"role":"plan","path":"TASK-WF-exploreRecorderG-20261227-063132.md","line_start":63,"line_end":68,"quote":"The section holds exactly one proposed rule and a table of observed gap per token kind."}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"A session writing a still-open package's record passes the selection, so it can belong to one of the 12.","refs":[],"citations":[{"role":"plan","path":"TASK-WF-exploreRecorderG-20261227-063132.md","line_start":49,"line_end":49,"quote":"finds none for any finished package"}]}
{"id":"F3","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"survey.session_paths also returns helper files.","refs":[],"citations":[{"role":"plan","path":"TASK-WF-exploreRecorderG-20261227-063132.md","line_start":49,"line_end":49}]}
```
