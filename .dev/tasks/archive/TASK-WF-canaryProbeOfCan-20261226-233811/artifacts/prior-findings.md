```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 1
confidence_calibrated: 0.76
citations_total: 19
citations_revalidated: 16
citations_dropped: 3
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

> **WARN.** The source text carries no labelled requirement ids (`parsed-sparse`) and the blind score of the first card is 0.76, under 0.85. Both would normally send this review to a second tier with more reviewers. The caller passed `--depth quick`, which keeps it in the first tier. One reader wrote these findings.

## In plain words

Background: This is the review of the plan for a small probe: four candidate models each answer, 5 times, the built-in test claims ("canaries") of the stop-rule plan review, and the review's own script says whether it would accept each answer. The plan has 2 tasks: build the probe script with a test, then freeze, run and write the result note. It was read against its source text and against the real code.
What each answer does: No answer needed. The verdict is PASS with notes: no blocking finding, 2 Medium findings, 2 Notes. The next step is one pass that repairs the 2 Medium findings on a copy of the plan, then one final review.
Risks: Nothing was run, so every finding rests on reading files. One reader, the session that also wrote the plan, did the review. The first draft held a blocking finding (the two models that are not Claude models might not answer to their plain names); the citation check showed that a record of 2026-12-19 and the evaluation code contradict it, and it was withdrawn. A finding could still be wrong; the repaired plan is reviewed again.

**Verdict: PASS (with notes).** Counts: 0 blocking, 2 Medium, 2 Note. Simple plan: no.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | a small probe script under .dev/eval-workspaces/exp-autonomy-suite/ (new file only; no file of the runner run.py, sandbox.py or the skill changes) | .dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/source.md:1 | Task 1, Constraints |
| INF-002 | gives the review script's own canary batch | .dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/source.md:1 | Task 1 |
| INF-003 | with the same grader prompt the review sends its grader, built from the skill text and scripts/stoprule.py, no real plan | .dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/source.md:1 | Task 1 |
| INF-004 | to four candidate grader models, 5 replies each: claude-haiku-5-5 (baseline), claude-sonnet-5-6 (what the agent file finding-grader names), gpt-6-luna and muse-ember-1.1 | .dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/source.md:1 | Constraints, Task 1 |
| INF-005 | No GLM 5.4 | .dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/source.md:1 | Constraints, Task 1 |
| INF-006 | For every reply record: accepted or rejected by the stoprule script and why, words per reason, served model as read from the call (not from a setting), cost | .dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/source.md:1 | Task 1, Task 2 |
| INF-007 | The plan must freeze the prompt (by sha256), the candidate list and the count of 5 before the first call | .dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/source.md:1 | Constraints, Task 1, Task 2 |
| INF-008 | size the test small first | .dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/source.md:1 | Constraints, Task 2 |
| INF-009 | The plan must also state, quoted from the skill text (SKILL.md of sc-spec-panel-stoprule-protocol) and from stoprule.py, what happens when the grader and the reviewer are the same model class | .dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/source.md:1 | Constraints |
| INF-010 | a result table and one proposal for the grader seat, brought to the coordinator | .dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/source.md:1 | Task 2 |
| INF-011 | the seat change itself is not part of this plan and no full job run is part of it | .dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/source.md:1 | Constraints |

Coverage over the inferred rows: 1.0 (11 of 11). The source is one line with no labelled requirement ids, so the parsed-only coverage is undefined and the label `parsed-sparse` applies. A matched row says the plan has text for the requirement.

## Findings

In a review before execution a finding is a gap between the plan and its source or the real code, not a deviation of finished work, so the deviation classes do not apply. "Plan" is the plan file of the package, "script" is `stoprule.py`.

### Blocking

None.

Withdrawn before publication: the draft's F1 said that Task 1 asks the gateway for the plain ids `gpt-6-luna` and `muse-ember-1.1` while the Decide seat agents ask for names with the prefix `claude-gw-`, so half of the calls could fail. The citation check contradicted it: the evaluation code of the Decide panel launches each model by its plain id and treats a `claude-gw-` name on the wire as invalid evidence, and a recorded smoke run of 2026-12-19 shows both models asked for by plain id and served under that id. That record was not repeated here; the plan's smoke step and its served-model rule catch a change since then.
  - Evidence (source): src/superclaude/cli/review/decide/eval/runner.py:24-26
  - Evidence (source): .dev/tasks/done/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/lr0-smoke.md:74-88

### Medium

- **F2** (reviewer label MAJOR): Medium: the probe scores single replies, but the review gives its grader two tries per batch: a first rejected reply is followed by one re-send, and only a second reject leaves the claims unconfirmed. The plan's result note and proposal rule do not say how a per-reply count relates to a review outcome, so a reader of "4 of 5 accepted" cannot tell what it means for a job. The note should state the two-try rule next to the table and say that "5 of 5" is stricter than the review itself.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/TASK-WF-canaryProbeOfCan-20261226-232130.md:58-60
  - Evidence (source): src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:884
  - Evidence (source): src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:888
  - Evidence (source): src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md:25
- **F3** (reviewer label MAJOR): Medium: Task 1 says each call runs with "no tools" and names no way to get that. The job runner passes an explicit tool list with `--tools`, and a call started without a tool option gets the default tools. The evaluation code of the Decide panel already turns tools off with `--tools` followed by an empty value. Name that option and value; the batch holds no file to read, so the grader agent's one tool, `Read`, is not needed.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/TASK-WF-canaryProbeOfCan-20261226-232130.md:40
  - Evidence (source): .dev/eval-workspaces/exp-autonomy-suite/run.py:152
  - Evidence (source): src/superclaude/agents/finding-grader.md:4
  - Evidence (source): src/superclaude/cli/review/decide/eval/runner_supervisor.py:611-612

### Notes

- **F4** (reviewer label MINOR): Note: the cost per call is taken from `total_cost_usd` of the call's result record. The plan does not say whose figure that is. The note should label the column "as reported by the call".
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/TASK-WF-canaryProbeOfCan-20261226-232130.md:41
- **F5** (reviewer label MINOR): Note: "the words of each `why`" has no value for a reply that is not valid JSON lines. Say that the field is empty then.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/TASK-WF-canaryProbeOfCan-20261226-232130.md:41

## What was checked and held

- The functions the plan loads exist with the behaviour it relies on: `load_canaries` splits the file by `answer`, `render_batch` renders a canary item without any claim record and reads only `ratchet` from the begin record for it, and `evaluate_reply` returns the reason text `wrong canary answer on ...`.
  - Evidence (source): src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:634
  - Evidence (source): src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:741-751
  - Evidence (source): src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:839
- The canary file holds 8 claims, 4 true and 4 false, as Task 1's test expects.
  - Evidence (source): src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json:1-58
- The same-class statement in the Constraints matches the script and the skill text: the marker is added only in `finalize`, only when both options are passed; the text that holds it is printed into the report's last comment line and read back by the check step, and neither acts on the marker.
  - Evidence (source): src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:1585-1592
  - Evidence (source): src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md:29
- The suite sets the grader to haiku where the source says it does, and the agent file names sonnet.
  - Evidence (source): .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:211
  - Evidence (source): src/superclaude/agents/finding-grader.md:5

## Limits of this review

- No command, test or model run was started; every finding rests on reading files.
- One reader (this session, which also wrote the plan) made the findings.
- The depth `quick` kept the review in the first tier against a signal that would have escalated it.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 16` = 0.0
- Dropped citations (3): the two agent-file lines that carried the withdrawn F1, and `canaries.json:7`, which named one line for a claim about the whole file (replaced by lines 1-58).

## Recommendations

### Recommendation R-001: Repair the Medium findings in one separate pass

- **File:** .dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/TASK-WF-canaryProbeOfCan-20261226-232130.md
- **Change:** Repair F2 (state the two-try rule in the result note) and F3 (name `--tools` with an empty value).
- **Verifier:** The final review reports neither again.
- **Linked deviation(s):** F2, F3
- **Priority:** P1

## Findings block

```findings-v2
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "The probe scores single replies while the review gives its grader two tries per batch; the result note does not say how the per-reply count relates to a review outcome.", "refs": [], "anchor": "a candidate is fit when 5 of 5 replies are accepted", "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/TASK-WF-canaryProbeOfCan-20261226-232130.md", "line_start": 58, "line_end": 58, "quote": "a candidate is fit when 5 of 5 replies are accepted"}]}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Task 1 says no tools and names no option; a call without a tool option gets the default tools.", "refs": [], "anchor": "the `ISOLATION_ARGS`, no tools and an environment from `build_call_env`", "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/TASK-WF-canaryProbeOfCan-20261226-232130.md", "line_start": 40, "line_end": 40, "quote": "the `ISOLATION_ARGS`, no tools and an environment from `build_call_env`"}]}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "The plan does not say whose figure the recorded cost is; the result note should label it as reported by the call.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/TASK-WF-canaryProbeOfCan-20261226-232130.md", "line_start": 41, "line_end": 41}]}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "The words-per-reason field has no value for a reply that is not valid JSON lines.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-canaryProbeOfCan-20261226-232130/TASK-WF-canaryProbeOfCan-20261226-232130.md", "line_start": 41, "line_end": 41}]}
```
