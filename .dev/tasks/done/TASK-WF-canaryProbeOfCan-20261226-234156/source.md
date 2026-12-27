Canary probe of candidate grader models for the plan review of the headless issue job suite (issue 1667 part 01 follow-up, before part 02). Why: the suite sets the review grader to haiku (.dev/eval-workspaces/exp-autonomy-suite/sandbox.py, the line that writes model: haiku into the copied agents/finding-grader.md) and that model failed the stop-rule review 3 times of 3 (twice on the reason length rule before the fix of issue 1944, once on canary claim C2 in run J1-B-1-20261226T230730Z-cf85). What to build: a small probe script under .dev/eval-workspaces/exp-autonomy-suite/ (new file only; no file of the runner run.py, sandbox.py or the skill changes) that gives the review script's own canary batch (src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json, with the same grader prompt the review sends its grader, built from the skill text and scripts/stoprule.py, no real plan) to four candidate grader models, 5 replies each: claude-haiku-5-5 (baseline), claude-sonnet-5-6 (what the agent file finding-grader names), gpt-6-luna and muse-ember-1.1. No GLM 5.4. For every reply record: accepted or rejected by the stoprule script and why, words per reason, served model as read from the call (not from a setting), cost. The plan must freeze the prompt (by sha256), the candidate list and the count of 5 before the first call, and size the test small first (owner 2026-12-24: smallest test, then extrapolate). The plan must also state, quoted from the skill text (SKILL.md of sc-spec-panel-stoprule-protocol) and from stoprule.py, what happens when the grader and the reviewer are the same model class (the job session runs on sonnet), because that decides whether sonnet can hold the grader seat. Output: a result table and one proposal for the grader seat, brought to the coordinator; the seat change itself is not part of this plan and no full job run is part of it. Files: .dev/eval-workspaces/exp-autonomy-suite/ (new probe script, a result note), read-only: sandbox.py, run.py, src/superclaude/skills/sc-spec-panel-stoprule-protocol/{SKILL.md,scripts/stoprule.py,refs/canaries.json}, src/superclaude/agents/finding-grader.md

## Revision 1

- Replaces package: TASK-WF-canaryProbeOfCan-20261226-232130 (archived under .dev/tasks/archive/TASK-WF-canaryProbeOfCan-20261226-232130/)
- Review report: .dev/reflect/pre-canaryProbeOfCan-20261226232346/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 2

- Replaces package: TASK-WF-canaryProbeOfCan-20261226-233811 (archived under .dev/tasks/archive/TASK-WF-canaryProbeOfCan-20261226-233811/)
- Review report: .dev/reflect/finalreview-canaryProbeOfCan-20261226234500/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
