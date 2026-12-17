# Reviewer brief (common part), UC-1 pre-execution review

You audit a PLAN before anyone executes it. You are read-only: no commands, no edits.

Plan under review: `.dev/tasks/to-do/TASK-WF-buildIncrementI2-20261214-141042/TASK-WF-buildIncrementI2-20261214-141042.md` (20 tasks, 7 phases).
Driving spec (the request it must satisfy, verbatim): `.dev/tasks/to-do/TASK-WF-buildIncrementI2-20261214-141042/source.md`.
Design the request points at: `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` (sections 8, 10, 11, 11.1, 11.2, 12, 14, 15), the never-overwrite result `.dev/brainstorms/20261209-iteration-planning-skill/result-r3g.md`, the I-1 result `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i1.md`, and the requirements `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md` (section 7.8).
Code the plan changes: `src/superclaude/skills/sc-iteration-plan-protocol/` (scripts/iterplan.py, scripts/lib/*.py, data/*.json, refs/*.md, SKILL.md) and the tests in `tests/skills/iteration_plan/`.
Codegraph run state: `index_state: unresolved`. Do NOT rely on codegraph for citations: use Grep and Read only, and Read every range you cite.

What counts as a finding. Report only real defects, each with evidence you read yourself (`path:line`). A finding is BLOCKING only if one of these holds, and you must say which: (Decision) correcting it would change what a task builds, its order or an acceptance check, or the plan states a false reason; (Missing) a requirement of the source or design that the plan must build is absent in substance; (Safety) following the plan would write to GitHub during the build, weaken the guard on the `Approved` write, expose a secret, or step outside the declared scope. A real defect that nothing else rests on is MEDIUM. Wording, labels, a wrong line number on a true statement are NOTE. Do not invent findings: if you find none in your lens, say what you checked and why you conclude there is no defect.

Return format (plain text, no files): first a line `LENS: <your lens>`; then one block per finding:
`ID: R<n>-F<k> | GRADE: Blocking(Decision|Missing|Safety) or Medium or Note | TASKS: <task numbers> | EVIDENCE: <path:line, what you read> | CLAIM: <one sentence> | FIX: <the smallest change to the plan text>`;
then `CHECKED:` a short list of what you verified with no defect; then `CONFIDENCE: <0.00 to 1.00>`.
Keep it under 900 words.
