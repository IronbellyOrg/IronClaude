```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 1
confidence_calibrated: 0.69
citations_total: 47
citations_revalidated: 47
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **WARN.** The source text carries no labelled requirement ids (`parsed-sparse`) and the blind score of the first card is 0.69, under 0.85. Both would normally send this review to a second tier with two more reviewers. The caller passed `--depth quick`, which keeps it in the first tier. One reader wrote these findings.

## In plain words

Background: This is the review of the plan for issue 1944 (the stop-rule plan review throws a grader's verdict away when only its free-text reason is over 25 words, and its record names the grader model `sonnet` although nothing checked which model answered). The plan has 3 tasks: change the script, change how the model is recorded, change the skill text. It was read against its source text and against the real code.
What each answer does: No answer needed. The verdict is FAIL with 1 blocking finding. The next step is a repair of that finding on a copy of the plan, a second review, then one pass for the 2 Medium findings and one final review.
Risks: Nothing was run, so every finding rests on reading files. One reader did the review, and the check of the citations is by one further agent. A finding could be wrong; the repaired plan is reviewed again.

**Verdict: FAIL.** Counts: 1 blocking (0 labelled CRITICAL), 2 Medium, 1 Note. Simple plan: no.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | a reply line that is valid except that its why string has more than 25 words is accepted; blocking and q2 are kept unchanged | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Task 1 |
| INF-002 | the stored reason holds the first 25 words and the grade record says it was cut | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Task 1 |
| INF-003 | the raw reply stays stored unchanged in the grade-raw record | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Task 1 |
| INF-004 | Every other rejection stays exactly as it is | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Task 1 |
| INF-005 | the record names the served model only when the calling session passes one; with no value passed it records unknown | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Task 2 |
| INF-006 | never a model that was not checked | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Task 2 (see F1 for Task 3) |
| INF-007 | the same-class suffix logic keeps working | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Task 2 |
| INF-008 | say in the skill text how the session passes the value | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Task 3 |
| INF-009 | Nothing may let a review confirm fewer findings than its grader marked | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Constraints |
| INF-010 | The frozen rubric refs/rubric.md | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Constraints |
| INF-011 | the model line of src/superclaude/agents/finding-grader.md (sonnet) do not change | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Constraints |
| INF-012 | The 25-word limit stays the format rule told to the grader | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Constraints |
| INF-013 | A test with a reply whose only fault is a why over 25 words fails before the change and passes after it | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Task 1 |
| INF-014 | one test per other rejection still passes | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Task 1 |
| INF-015 | a test shows a blocking true mark with an overlong reason ends as a confirmed finding and not as unconfirmed | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Task 1 |
| INF-016 | a test pins the grader model record | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Task 2 |
| INF-017 | a test or the existing ones show that no review that fails today for a reason of substance passes after the change | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Task 3 |
| INF-018 | make sync-dev then make verify-sync pass and the plugin copy check passes | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Task 3 |
| INF-019 | installed primitives name no src/superclaude path; never stage .claude | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Constraints |
| INF-020 | any test that pins grader_model=sonnet as a default | .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1 | Task 2 |

Coverage over the inferred rows: 1.0 (20 of 20). The source is one line with no labelled requirement ids, so the parsed-only coverage is undefined and the label `parsed-sparse` applies. A matched row says the plan has text for the requirement; F1 shows that one sentence of Task 3 works against row INF-006.

## Findings

In a review before execution a finding is a gap between the plan and its source or the real code, not a deviation of finished work, so the deviation classes do not apply. "Plan" is the plan file of the package, "script" is `stoprule.py`.

### Blocking

- **F1** (reviewer label MAJOR): Blocking (Decision): Task 3 tells the skill text to say that a session passes `--grader-model` "when the session knows it (for example from its own model setting for sub-agents)". A model setting is the model a session asks for, not the model that answered. The grader agent asks for `sonnet`, and the fault the source describes is that the record names a model "although nothing checked it". A skill row written from this sentence tells every session to pass its setting, so the record would again name an unchecked model, against the source's "never a model that was not checked" and against the sentence "It never names a model that was not checked." of the same plan line. Correcting it changes the required behaviour of row S9. Fix: the value is passed only when the session read the served model id from the grader call's own result or transcript; a requested model, an alias or a setting is never passed; otherwise the option is left out.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/TASK-WF-issue1944OfIronb-20261226-211854.md:75
  - Evidence (spec): .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md:1
  - Evidence (source): src/superclaude/agents/finding-grader.md:5

### Medium

- **F2** (reviewer label MAJOR): Medium: the script is a frozen scorer file of the finished grader study `grader-eval-1438-2`, and that study's code checks replies with the script's own `evaluate_reply` and `parse_grader_reply`. The plan names neither the study nor its test file. After Task 1 the stored hash of the script no longer matches, so the full `verify` of that study reports a mismatch and a further `run` stage is refused; scoring still works because the script is left out of the scoring file list on purpose. The study's valid-reply figures were measured with the old rule. Nothing the source names rests on this, so it does not block. Fix: Task 1 names these dependents, adds `uv run pytest tests/review/test_grader_evaluation.py -q` (unedited) to its checks, and records in an artifact that the study files are not edited and what now mismatches, for the coordinator.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/TASK-WF-issue1944OfIronb-20261226-211854.md:31
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/TASK-WF-issue1944OfIronb-20261226-211854.md:47
  - Evidence (source): src/superclaude/cli/review/grader_eval/freeze.py:52
  - Evidence (source): tests/review/grader_eval/studies/grader-eval-1438-2/freeze.json:31
  - Evidence (source): src/superclaude/cli/review/grader_eval/batches.py:138
  - Evidence (source): src/superclaude/cli/review/grader_eval/runner.py:168
  - Evidence (source): src/superclaude/cli/review/grader_eval/runner.py:398
  - Evidence (source): src/superclaude/cli/review/grader_eval_cmd.py:171
- **F3** (reviewer label MAJOR): Medium: the test of old reports covers the weaker case only. The plan keeps an old report valid when a reply that was rejected for a long reason now replays as accepted, and asks for a test of a report with one such reject. The case that matters is an old report whose first reply was rejected for a long reason and whose second reply was accepted, so that the review ended PASS: without the new rule `check` would expect grades from both replies, and such a report would be refused by the plan gate of `/sc:implement`, which runs `check` on it. The rule as written covers that case; no test is asked for it. Fix: add that case (attempt 1 old reject, attempt 2 accepted, verdict PASS, `check` exits 0) to the test in the fifth acceptance line of Task 1.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/TASK-WF-issue1944OfIronb-20261226-211854.md:39
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/TASK-WF-issue1944OfIronb-20261226-211854.md:46
  - Evidence (source): src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:1630-1650
  - Evidence (source): src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:358-420

### Notes

- **F4** (reviewer label MINOR): Note: a user test guide for the tag v6.4.0 says "`grader_model=sonnet` is the default recorded when no `--grader-model` is passed". It stays true for that tag; the plan does not say that it is left as it is. Say so in the pull request text.
  - Evidence (doc): docs/testing/v6.4.0/user/D15-spec-panel-stoprule.md:219

## What was checked and held

- Every line number the plan cites in the script and in `tests/skills/test_stoprule_script.py` was read and is right (prompt line 763, `parse_grader_reply` 789, `cmd_apply_grades` 833, `cmd_finalize` 1558, `cmd_check` 1611, the option default 2013, the tests at 842 and 852), and so is the length check at line 810 that the source names.
  - Evidence (source): src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:810
  - Evidence (source): src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:2013
  - Evidence (source): tests/skills/test_stoprule_script.py:842
- The stored reason of a grade is written in one place and read nowhere else in the script, so cutting it changes nothing a reviewer or the reviser is told.
  - Evidence (source): src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:893
- The ledger reader copies the grader model as text, so the value `unknown` needs no reader change.
  - Evidence (source): src/superclaude/cli/review/ledger.py:613
- The legacy rule of Task 1 for `check` is needed and safe: the new message `why missing or not a string` cannot be mistaken for the old one, and a reply with a long reason plus another fault still replays as a reject.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/TASK-WF-issue1944OfIronb-20261226-211854.md:35

## Limits of this review

- No command, test or model run was started; every finding rests on reading files.
- One reader (this session, which also wrote the plan) made the findings; the blind score of the card is 0.69. The calibrator's agent file asks for the model `sonnet`; which model answered was not read.
- The depth `quick` kept the review in the first tier against two signals that would have escalated it.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 47` = 0.02
- [INFERRED] Without `--grader-model` the `,same-class` mark is never written, so a report no longer shows that the grader and the reviewer ran on the same model; the source accepts this by asking for `unknown` when no value is passed.

## Recommendations

### Recommendation R-001: Repair F1

- **File:** .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/TASK-WF-issue1944OfIronb-20261226-211854.md
- **Change:** In Task 3, row S9: replace "when the session knows it (for example from its own model setting for sub-agents)" by a rule that the value is passed only when the session read the served model id from the grader call's own result or transcript, and that a requested model, an alias or a setting is never passed.
- **Verifier:** The Task 3 acceptance line that pins the `unknown` sentence also pins a phrase of that rule.
- **Linked deviation(s):** F1
- **Priority:** P0

### Recommendation R-002: Repair the Medium findings in one separate pass

- **File:** .dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/TASK-WF-issue1944OfIronb-20261226-211854.md
- **Change:** Once no blocking finding is open, repair F2 (name the frozen study and its test file in Task 1 and record the mismatch) and F3 (add the reject-then-accepted report to the old-report test).
- **Verifier:** The final review reports neither again.
- **Linked deviation(s):** F2, F3
- **Priority:** P1

## Findings block

```findings-v2
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "lens": "reflect-pre", "claim": "Task 3 tells sessions to pass their own model setting as the grader model; a setting is the requested model, not the served one, so the record would again name an unchecked model.", "refs": ["INF-006"], "anchor": "when the session knows it (for example from its own model setting for sub-agents)", "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/TASK-WF-issue1944OfIronb-20261226-211854.md", "line_start": 75, "line_end": 75, "quote": "when the session knows it (for example from its own model setting for sub-agents)"}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/source.md", "line_start": 1, "line_end": 1, "quote": "never a model that was not checked"}]}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "stoprule.py is a frozen scorer of the finished grader study grader-eval-1438-2 and its reply check is used by that study's code; the plan names neither, and the study's full verify and run refuse after the change.", "refs": [], "anchor": "its copy `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`, and `tests/skills/test_stoprule_script.py`.", "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/TASK-WF-issue1944OfIronb-20261226-211854.md", "line_start": 31, "line_end": 31}, {"role": "spec", "path": "src/superclaude/cli/review/grader_eval/freeze.py", "line_start": 52, "line_end": 52}]}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "The old-report test covers only a reject-only ledger; the case of an old reject followed by an accepted second reply (verdict PASS), which the implement plan gate would refuse without the new rule, has no test.", "refs": [], "anchor": "A test builds a ledger that holds a `grade-raw` with an overlong reason and a `grade-reject` with the old reason text for it", "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-issue1944OfIronb-20261226-211854/TASK-WF-issue1944OfIronb-20261226-211854.md", "line_start": 46, "line_end": 46}]}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "The v6.4.0 user test guide states the old default grader_model=sonnet; the plan does not say it is left as it is.", "refs": [], "citations": [{"role": "spec", "path": "docs/testing/v6.4.0/user/D15-spec-panel-stoprule.md", "line_start": 219, "line_end": 219}]}
```
