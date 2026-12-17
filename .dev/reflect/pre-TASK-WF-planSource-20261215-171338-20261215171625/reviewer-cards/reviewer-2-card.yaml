# Reviewer 2 card (qa, model class haiku (pin), pre-execution plan review of issue 1399)
# Saved by the orchestrator from the reviewer's returned text. NOTE: the reviewer reported itself as "GPT-5.5", which differs from the pinned claude-haiku-5-5 (identity_mismatch_suspected: true).

persona: qa
model_class: haiku
model: claude-haiku-5-5
model_observed: GPT-5.5 (reviewer_model_self_report)

Reviewer verdict: FAIL, three blocking findings and one non-blocking coverage finding. Total deviations 4.

## Sources
- Plan: .dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md
- Spec: .dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md
- Coverage matrix: .dev/reflect/pre-TASK-WF-planSource-20261215-171338-20261215171625/artifacts/coverage-matrix.json

## Deviations

| # | Category | Location | What diverged | Evidence | Severity |
|---|---|---|---|---|---|
| F1 | Drift | Plan lines 196, 203 | Blocking (Safety): migrating the recurring ask job can delete the existing job without replacing it. The plan accepts removal followed by failed creation; the spec requires keeping the old job intact until a replacement is created or verified. Printing a recovery command does not preserve the deleted job. | Spec lines 12, 349; plan lines 196, 203 | HIGH |
| F2 | Drift | Plan lines 194, 201 | Blocking (Decision): an absent session-reuse field is treated as unchanged ("exists"); the spec says it counts as not reused. Changes the required migration reporting and its acceptance check. | Spec lines 12, 347; plan lines 194, 201 | MEDIUM |
| F3 | Drift | Plan lines 106, 115, 123 | Blocking (Decision): the connected-terminal answer step can write the first standing record before the alert step discovers a corrupt waiting-state file. The plan makes the alert step the only reader of the waiting-state file; the answer step can already write the record. This defeats the stated order "unreadable input gives unknown first and writes nothing". | Plan lines 73, 77, 106, 115, 123; spec line 85 | HIGH |
| F4 | Drift | Coverage matrix lines 15-489 | Medium: the coverage calculation has no individual rows for the missing-field migration rule, preserving the old job on replacement failure, the release-catalogue update or the routing-list update; the latter two are covered by the plan, the former two are contradicted. | Spec lines 222-223, 347-349; plan line 225 | MEDIUM |

### Failure details
- F1: after a failed replacement the plan relies on the next ordinary install call to recreate the missing job; the installer treats an absent job as a new creation (src/superclaude/cli/asks/net.py:83-99) and the plan keeps an enabled-by-default creation argument builder (plan lines 180, 186), so nothing retains the deleted job's disabled setting; recovery can turn on a job that was off, contrary to spec line 183.
- F2: the spec's review instructions say "a missing reuseSession counts as not reused"; plan lines 194 and 201 choose the opposite rule with no evidence authorizing the change.
- F3: input combination: one connected, matched terminal passing the identity check, no standing record, a corrupt waiting-state file. The answer step writes the first record, then the alert step reads the corrupt file; returning unknown afterwards cannot undo the write. No planned acceptance test combines these conditions.

## Adherence summary
Spec units audited 48 (43 matrix rows plus five extra instructions); fully adherent 44; Authorized expansion 0, Necessary deviation 0, Drift 4, Regression 0.

## Notes
- Read the brief, plan, spec and matrix; checked all 16 task bodies. No checkbox or numbered-list task lines; REQ ids occur on Covers lines inside task bodies.
- The no-Coder-edit prohibition is carried by the plan constraints; its unmapped matrix row is not missing work.
- The spec allows dropping the simulated scheduled-run test; the plan does so.
- The no-write assertion in Task 5 can reasonably be read as applying to that task's branch; not treated as a blocking contradiction.
- A search under .dev found no automation-help capture; the reviewer did not claim a create-disabled option is unavailable.
- No commands or tests were run, no live Orca state checked, no files written.

## Findings block

```findings-v2
{"id":"F1","severity":"CRITICAL","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"Blocking (Safety): job migration removes the old job before replacement succeeds, against the required preservation rule. Failed recovery also loses the disabled setting and can recreate the job enabled.","refs":["REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":194,"line_end":203},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":180,"line_end":186},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":349,"line_end":349},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":183,"line_end":183}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Blocking (Decision): the migration task returns exists when the session-reuse field is absent, but the specification explicitly requires treating that missing field as not reused. Its acceptance check pins the opposite behavior.","refs":["REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":194,"line_end":201},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":347,"line_end":347},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":12,"line_end":12}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Blocking (Decision): the answer step can write the first standing record before the alert step reads a corrupt waiting-state file. This contradicts the required unreadable-input-first order and no-write behavior.","refs":["REQ-1399002","REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":73,"line_end":77},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":106,"line_end":115},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":123,"line_end":123},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":85,"line_end":85}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Medium: the coverage matrix omits the missing-field migration rule, replacement-failure preservation, release-catalogue changes and routing-list changes. Broad requirement matches hide two explicit plan contradictions.","refs":[],"citations":[{"role":"plan","path":".dev/reflect/pre-TASK-WF-planSource-20261215-171338-20261215171625/artifacts/coverage-matrix.json","line_start":15,"line_end":489},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":222,"line_end":223},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":347,"line_end":349},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":225,"line_end":230}]}
```
reviewer_model_self_report: GPT-5.5
