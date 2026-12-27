```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.86
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: the plan for issue 1950 (start every retry adviser on the sonnet name) was checked against its spec before any code change. Verdict: FAIL, 2 blocking findings.
What each answer does: No answer needed; the planning command repairs the blocking findings itself.
Risks: following the plan as written would leave one test unable to pass and would make the rule text contradict itself about the substitute marker.

## Coverage

4 of 4 labelled requirements are named by a task (`coverage_pct` 1.0). Of 29 inferred rows, word matching maps 8 (`coverage_pct_union` 0.3636); the second reviewer walked the unmatched rows and found them delivered in substance, except the incomplete test update in M1.

## Findings

All plan line numbers are of `.dev/tasks/to-do/TASK-WF-issueSummary-20261227-030540/TASK-WF-issueSummary-20261227-030540.md`.

### M1 (Blocking, Decision): a kept test edit loses its target sentence
The plan keeps the other mutations' anchors (plan:41) while rewriting the sentence to "on either ladder" (plan:84). The "except adviser B" mutation searches for "Every adviser on the primary ladder is launched" (tests/skills/test_implement_launch_alias.py:179-184) and the helper demands exactly one match (tests/skills/test_implement_launch_alias.py:160-162), so the run at plan:97 cannot pass. Fix: keep "on the primary ladder" and change only the alias name.

### M2 (Blocking, Decision): the substitute marker spreads to the fallback list
Plan:84 puts `family-fallback` on any non-`claude-` pick on either ladder, while the kept text limits it to primary-ladder ids (src/superclaude/skills/sc-implement-protocol/refs/retry.md:209) and plan:42 keeps the resolver computing it "as today". Fix: limit the marker sentence to the primary ladder or to an unreachable other family, and say the same in Task 5 (plan:120).

### M3 (Medium): the issue's search check will not pass word for word
The spec allows only lines about an executor's own model (source.md:60); line 182 and line 207 of retry.md also keep the word (plan:23). Fix: state it when asking for plan approval.

### M4 (Medium): the worked table can read as a change of rung
The rows show `sonnet` even for "top rung" (plan:62-65). Fix: say the cells give the launch name, not the picked rung.

### M5 (Note)
Plan:105 says six line edits; Task 3 changes nine lines.

### M6 (Note)
The test header still says five mutations (tests/skills/test_implement_launch_alias.py:5-6).

## Recommendations

- R-001 (P0): in Task 1 and Task 3 keep "Every adviser on the primary ladder is launched on `sonnet`" and limit the marker to primary-ladder picks. Verifier: the launch test file passes. Linked: M1, M2.
- R-002 (P1): add the launch-name sentence for the table and name lines 182 and 207 at approval. Verifier: re-read retry.md lines 192-207. Linked: M3, M4.
